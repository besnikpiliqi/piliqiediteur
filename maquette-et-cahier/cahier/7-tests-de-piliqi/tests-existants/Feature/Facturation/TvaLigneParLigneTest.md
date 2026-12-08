# `tests/Feature/Facturation/TvaLigneParLigneTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (3)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 15 ; sorts : adapter 1, garder 2

## `test_une_facture_professionnelle_calcule_la_tva_ligne_par_ligne_et_ajuste_un_centime_par_taux`

- **Ligne** : 76
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `factureProfessionnelle()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['0.83', '0.17', '1.00'], ['8.53', '0.47', '9.00'], ['3.34', '0.66', '4.00'],], $this->montantsDesLignes($facture))
2. $this->assertSame(['12.70', '1.30', '14.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_contenu_signe_et_le_pdf_portent_les_montants_de_chaque_ligne`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `factureProfessionnelle()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([['ht' => 83, 'tva' => 17, 'ttc' => 100], ['ht' => 853, 'tva' => 47, 'ttc' => 900], ['ht' => 334, 'tva' => 66, 'ttc' => 400]], array_map(static fn (array $ligne): array => Arr::only($ligne, ['ht', 'tva', 'ttc']), $document['lignes']),)
2. $this->assertSame([['taux' => 2000, 'ht' => 417, 'tva' => 83, 'ttc' => 500], ['taux' => 550, 'ht' => 853, 'tva' => 47, 'ttc' => 900],], $document['ventilation'])
3. $this->assertSame(['ht' => 1270, 'tva' => 130, 'ttc' => 1400], $document['totaux'])
4. $this->assertStringContainsString('<td>Cheville<span class="sous">PU HT exact : 1,666667 €</span></td><td class="montant">2</td><td class="montant">1,67 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">3,34 €</td>', preg_replace('/>\s+</', '><', $html))
5. $this->assertStringContainsString('<td>20 %</td><td class="montant">4,17 €</td><td class="montant">0,83 €</td><td class="montant">5,00 €</td>', preg_replace('/>\s+</', '><', $html))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retour_d_une_ligne_ne_depasse_jamais_sa_part_de_tva`

- **Ligne** : 128
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `factureProfessionnelle()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $facture->client, [ ['ligne_facture_id' => $ligne->id, 'quantite' => 1]…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $facture->client, [ ['ligne_facture_id' => $ligne->id, 'quantite' => 1], ])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['1.67', '0.33', '2.00']], $this->montantsDesLignes($premierRetour))
2. $this->assertSame([['1.67', '0.33', '2.00']], $this->montantsDesLignes($secondRetour))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
