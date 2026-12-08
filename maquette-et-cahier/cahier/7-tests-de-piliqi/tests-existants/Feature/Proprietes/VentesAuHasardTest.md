# `tests/Feature/Proprietes/VentesAuHasardTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Ventes et calculs tirés au hasard.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 23 ; sorts : adapter 1

## `test_des_ventes_avoirs_paiements_et_contre_passations_au_hasard_gardent_leurs_regles`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : `$this->actingAs($this->responsable)` ; constantes lues : `GRAINE`, `NOMBRE_DE_CAS`, `STOCK_DE_DEPART`.
- **Geste** : `$this->jouer($etape)` ; `app(CloturerCaisseAction::class)` ; `->handle($this->responsable, $this->magasin, '2026-10-14')` ; `$this->verifierLesRegles()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (23) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail(sprintf("Le cas n° %d (graine %d) ne tient pas une règle.\nPlus petit cas qui échoue :\n%s\nÉchec : %s\nÀ garder comme test nommé, puis à corriger.", $rang, $tirage->graine, var_export($minimal, true), $echecMinimal->getMessage(),)) ⟵ VerifieDesProprietes::pourChaqueCas()
3. $this->assertSame($centimes($document->total_ttc), $lignes->sum(fn (LigneFacture|LigneAvoir $ligne): int => $centimes($ligne->montant_ttc)), "{$document->numero} : TTC différent de ses lignes.") ⟵ VentesAuHasardTest::verifierLesRegles()
4. $this->assertSame($centimes($document->total_ht), $lignes->sum(fn (LigneFacture|LigneAvoir $ligne): int => $centimes($ligne->montant_ht)), "{$document->numero} : HT différent de ses lignes.") ⟵ VentesAuHasardTest::verifierLesRegles()
5. $this->assertSame($centimes($document->total_tva), $lignes->sum(fn (LigneFacture|LigneAvoir $ligne): int => $centimes($ligne->montant_tva)), "{$document->numero} : TVA différente de ses lignes.") ⟵ VentesAuHasardTest::verifierLesRegles()
6. $this->assertSame($centimes($document->total_tva), array_sum(array_map(fn (array $taux): int => $centimes($taux['montant_tva']), $document->ventilation_tva)), "{$document->numero} : TVA différente de la somme de ses taux (BR-CO-14).") ⟵ VentesAuHasardTest::verifierLesRegles()
7. $this->assertSame($centimes($document->total_ht) + $centimes($document->total_tva), $centimes($document->total_ttc), "{$document->numero} : TTC différent de HT + TVA (BR-CO-15).") ⟵ VentesAuHasardTest::verifierLesRegles()
8. $this->assertSame($centimes($ligne->montant_ttc) - $centimes($ligne->montant_ht), $centimes($ligne->montant_tva), "{$document->numero} : TVA d'une ligne différente de son TTC moins son HT.") ⟵ VentesAuHasardTest::verifierLesRegles()
9. $this->assertGreaterThanOrEqual(0, $centimes($ligne->montant_tva), "{$document->numero} : TVA négative.") ⟵ VentesAuHasardTest::verifierLesRegles()
10. $this->assertLessThanOrEqual($vendue->quantite, $rendus->sum('quantite'), 'Un avoir rend plus d\'articles que la ligne.') ⟵ VentesAuHasardTest::verifierLesRegles()
11. $this->assertLessThanOrEqual($centimes($vendue->montant_ht), $rendus->sum(fn (LigneAvoir $ligne): int => $centimes($ligne->montant_ht)), 'Un avoir rend plus de HT que la ligne.') ⟵ VentesAuHasardTest::verifierLesRegles()
12. $this->assertLessThanOrEqual($centimes($vendue->montant_tva), $rendus->sum(fn (LigneAvoir $ligne): int => $centimes($ligne->montant_tva)), 'Un avoir rend plus de TVA que la ligne.') ⟵ VentesAuHasardTest::verifierLesRegles()
13. $this->assertSame($centimes($paiement->montant), $paiement->allocations->sum(fn ($allocation): int => $centimes($allocation->montant_alloue)), 'Un paiement ne vaut pas le total qu\'il impute.') ⟵ VentesAuHasardTest::verifierLesRegles()
14. $this->assertGreaterThanOrEqual(0, $facture->resteDuEnCentimes(), "{$facture->numero} : réglée au-delà de ce qu'elle doit.") ⟵ VentesAuHasardTest::verifierLesRegles()
15. $this->assertLessThanOrEqual(1, abs($centimes($taux['montant_tva']) - intdiv(2 * $base * $centimes($taux['taux_tva']) + 10000, 20000)), "{$facture->numero} : la TVA à {$taux['taux_tva']} % s'écarte de plus d'un centime de sa base x taux (BR-CO-17).") ⟵ VentesAuHasardTest::verifierLesRegles()
16. $this->assertSame(self::STOCK_DE_DEPART - $vendu + $rendu, (int) $produit->fresh()->stock_quantite, "Stock de {$produit->nom} incohérent.") ⟵ VentesAuHasardTest::verifierLesRegles()
17. $this->assertSame($tickets->sum(fn (Facture $facture): int => $centimes($facture->total_ttc)), $recapitulatif['ventes_particuliers']['ttc'], 'Les ventes de la clôture ne sont pas la somme de ses tickets.') ⟵ VentesAuHasardTest::verifierLesRegles()
18. $this->assertSame(-$avoirsDeTickets->sum(fn (Avoir $avoir): int => $centimes($avoir->total_ttc)), $recapitulatif['avoirs_particuliers']['ttc'], 'Les avoirs de la clôture ne sont pas, en déduction, la somme des avoirs de ses tickets.') ⟵ VentesAuHasardTest::verifierLesRegles()
19. $this->assertSame($recapitulatif['ventes_particuliers']['ttc'] + $recapitulatif['avoirs_particuliers']['ttc'], $centimes($cloture->total_ttc), 'Le net de la clôture n\'est pas ses ventes moins ses avoirs.') ⟵ VentesAuHasardTest::verifierLesRegles()
20. $this->assertSame((int) Paiement::query()->get()->sum(fn (Paiement $paiement): int => $centimes($paiement->montant)), $cloture->totalEncaisseEnCentimes(), 'Les encaissements de la clôture ne sont pas la somme des paiements du jour.') ⟵ VentesAuHasardTest::verifierLesRegles()
21. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($this->magasin)->anomalies(), 'Le vérificateur d\'intégrité trouve une anomalie.') ⟵ VentesAuHasardTest::verifierLesRegles()
22. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
23. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
