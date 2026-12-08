# `tests/Feature/Facturation/ExempleDeQuinzeLignesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (3)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 27 ; sorts : adapter 3

## `test_le_calcul_des_quinze_lignes_donne_les_montants_verifies`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `LIGNES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(array_map(fn (array $ligne): array => ['montant_ht' => $centimes($ligne[7]), 'montant_tva' => $centimes($ligne[8]), 'montant_ttc' => $centimes($ligne[9])], self::LIGNES), $calcul['lignes'],)
2. $this->assertSame([2000 => ['montant_ht' => 243677, 'montant_tva' => 48735, 'montant_ttc' => 292412], 550 => ['montant_ht' => 4550, 'montant_tva' => 250, 'montant_ttc' => 4800], 1000 => ['montant_ht' => 10859, 'montant_tva' => 1086, 'montant_ttc' => 11945],], $calcul['taux'])
3. $this->assertSame(['montant_ht' => 259086, 'montant_tva' => 50071, 'montant_ttc' => 309157], $calcul['total'])
4. $this->assertSame(array_map(fn (array $ligne): int => $calculateur->enMillioniemes($ligne[5]), self::LIGNES), array_map(fn (array $ligne): int => $calculateur->prixUnitaireHtExact($centimes($ligne[2]), $centimes($ligne[4])), self::LIGNES),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_a_un_professionnel_imprime_le_pu_ht_d_un_article_et_les_montants_verifies`

- **Ligne** : 141
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `LIGNES`, `TOTAUX`.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create())` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertSame(array_map(fn (array $ligne): array => [$ligne[7], $ligne[8], $ligne[9]], self::LIGNES), $vente->lignes->sortBy('ordre')->map(fn (LigneFacture $ligne): array => [$ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])->values()->all(),) ⟵ ExempleDeQuinzeLignesTest::assertMontantsEnregistres()
2. $this->assertSame(['2590.86', '500.71', '3091.57'], [$vente->total_ht, $vente->total_tva, $vente->total_ttc]) ⟵ ExempleDeQuinzeLignesTest::assertMontantsEnregistres()
3. $this->assertMontantsEnregistres($facture)
4. $this->assertSame(array_column(self::LIGNES, 5), $facture->lignes->sortBy('ordre')->pluck('prix_unitaire_ht')->all())
5. $this->assertStringContainsString("<td class=\"reference\">{$reference}</td><td>Article {$reference}<span class=\"sous\">PU HT exact : ".self::auMillionieme($puHtExact)."</span></td><td class=\"montant\">{$quantite}</td><td class=\"montant\">{$puHt}</td><td class=\"montant\">".self::remise($remise).'</td><td class="montant">'.self::taux($taux).'</td><td class="montant total-de-la-ligne">'.$this->euros($ht).'</td></tr>', $tableau, 'Ligne '.($rang + 1),)
6. $this->assertStringContainsString("<tr><td>{$taux}</td><td class=\"montant\">{$base}</td><td class=\"montant\">{$tva}</td><td class=\"montant\">{$ttc}</td></tr>", $html) ⟵ ExempleDeQuinzeLignesTest::assertTauxEtTotauxImprimes()
7. $this->assertMatchesRegularExpression('#<td class="libelle">'.$libelle.'</td><td class="montant">'.preg_quote(self::TOTAUX[$rang], '#').'</td>#', $html) ⟵ ExempleDeQuinzeLignesTest::assertTauxEtTotauxImprimes()
8. $this->assertTauxEtTotauxImprimes($html, 'Net à payer')
9. $this->assertContains($texte, $textes)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_panier_en_ticket_a_les_memes_montants_et_imprime_les_pu_ttc`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-11-10 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `LIGNES`.
- **Geste** : `$this->emettre(Client::factory()->create())` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(array_map(fn (array $ligne): array => [$ligne[7], $ligne[8], $ligne[9]], self::LIGNES), $vente->lignes->sortBy('ordre')->map(fn (LigneFacture $ligne): array => [$ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])->values()->all(),) ⟵ ExempleDeQuinzeLignesTest::assertMontantsEnregistres()
2. $this->assertSame(['2590.86', '500.71', '3091.57'], [$vente->total_ht, $vente->total_tva, $vente->total_ttc]) ⟵ ExempleDeQuinzeLignesTest::assertMontantsEnregistres()
3. $this->assertMontantsEnregistres($ticket)
4. $this->assertStringContainsString("<td class=\"reference\">{$reference}</td><td>Article {$reference}</td><td class=\"montant\">{$quantite}</td><td class=\"montant\">".$this->euros($puTtc).'</td><td class="montant">'.self::remise($remise).'</td><td class="montant">'.self::taux($taux).'</td><td class="montant total-de-la-ligne">'.$this->euros($ttc).'</td></tr>', $tableau, 'Ligne '.($rang + 1),)
5. $this->assertStringNotContainsString('PU HT', $tableau)
6. $this->assertStringContainsString("<tr><td>{$taux}</td><td class=\"montant\">{$base}</td><td class=\"montant\">{$tva}</td><td class=\"montant\">{$ttc}</td></tr>", $html) ⟵ ExempleDeQuinzeLignesTest::assertTauxEtTotauxImprimes()
7. $this->assertMatchesRegularExpression('#<td class="libelle">'.$libelle.'</td><td class="montant">'.preg_quote(self::TOTAUX[$rang], '#').'</td>#', $html) ⟵ ExempleDeQuinzeLignesTest::assertTauxEtTotauxImprimes()
8. $this->assertTauxEtTotauxImprimes($html, 'Net à payer')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
