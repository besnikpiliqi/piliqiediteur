# `tests/Feature/Facturation/NatureOperationTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (33)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 33 ; **assertions** (développées dans les aides) : 190 ; sorts : adapter 33

## `test_un_export_a_un_professionnel_se_paie_au_prix_hors_taxe_sans_tva_avec_sa_mention`

- **Ligne** : 143
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($this->clientAmericain(), [['produit_id' => $this->produit()->id, 'quantite' => 1000]], NatureOperation::Ex…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertSame([StatutFacture::Emise, 'FAC-LYON1-2026-000001'], [$facture->statut, $facture->numero])
2. $this->assertSame(['833.33', '0.00', '833.33'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
3. $this->assertSame(['0.00', '20.00', '1.00', '0.833333'], [$ligne->taux_tva, $ligne->taux_tva_du_prix, $ligne->prix_unitaire_ttc, $ligne->prix_unitaire_ht])
4. $this->assertSame(TransportPar::Magasin, $facture->transport_par)
5. $this->assertStringContainsString('Exonération de TVA, article 262 I du CGI', $this->pdf($facture))
6. $this->assertStringContainsString('New York', $this->pdf($facture))
7. $this->assertStringNotContainsString('PU TTC', $this->pdf($facture))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_un_export_a_un_professionnel_n_imprime_que_le_pu_ht_et_le_total_ht`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service (fraisAccessoires)` ; aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($this->clientAmericain(), [ ['produit_id' => $this->produit('7.00')->id, 'quantite' => 3], ['service_id' =>…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(['32.50', '0.00', '32.50'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertMatchesRegularExpression('#<th class="montant">Qté</th>\s*<th class="montant">PU HT</th>\s*<th class="montant">Rem.</th>\s*<th class="montant">TVA</th>\s*<th class="montant">Total HT</th>#', $pdf)
3. $this->assertMatchesRegularExpression('#<td class="montant">3</td>\s*<td class="montant">5,83 €</td>\s*<td class="montant">—</td>\s*<td class="montant">0 %</td>\s*<td class="montant total-de-la-ligne">17,50 €</td>#', $pdf)
4. $this->assertMatchesRegularExpression('#<td class="montant">1</td>\s*<td class="montant">15,00 €</td>\s*<td class="montant">—</td>\s*<td class="montant">0 %</td>\s*<td class="montant total-de-la-ligne">15,00 €</td>#', $pdf)
5. $this->assertStringContainsString('se vend à son prix catalogue TTC moins la TVA française de son taux', $pdf)
6. $this->assertStringContainsString(e('Le PU HT affiché est celui d\'un article : prix TTC moins sa TVA arrondie au centime (9,99 € TTC à 20 % : 8,32 € HT). La quantité × ce prix peut différer de quelques centimes du total HT de la ligne, calculé sur toute la quantité.'), $pdf)
7. $this->assertStringNotContainsString($colonneAbsente, $pdf)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_a_son_prix_de_reference_se_calcule_sans_tva_francaise_comme_un_produit`

- **Ligne** : 206
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service (auPrixDe)` ; aides : `magasin()`, `membre()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, $this->clientAmericain(), [['service_id' => $conseil->id, 'quantite' => 3, ...$ligne]], ['nature_operation' => NatureOperation::Pr…` ; `->handle($vendeur, $this->clientAmericain(), [['produit_id' => $this->produit('50.00')->id, 'quantite' => 3]], ['nature_operation' => NatureOperation…` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $prixVide)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['50.00', '20.00', '41.666667', '0.00', '125.00'], [$ligne->prix_unitaire_ttc, $ligne->taux_tva_du_prix, $ligne->prix_unitaire_ht, $ligne->taux_tva, $ligne->montant_ht])
2. $this->assertSame(['125.00', '0.00', '125.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
3. $this->assertSame('125.00', $export->total_ht)
4. $this->assertThrows(fn () => $prestation(['prix_unitaire_ttc' => '40.00']), AuthorizationException::class, 'Vendre « Conseil » à 40,00 € au lieu de 41,67 €, son prix de référence, '.DerogationsDePrix::AUTORISATION.'.')
5. $this->assertMatchesRegularExpression('#<td class="montant">3</td>\s*<td class="montant">41,67 €</td>\s*<td class="montant">—</td>\s*<td class="montant">0 %</td>\s*<td class="montant total-de-la-ligne">125,00 €</td>#', $this->pdf(app(EmettreFactureAction::class)->handle(self::auteur(), $prixVide)))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_export_a_un_particulier_se_paie_au_ht_de_son_panier`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon(Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1000]], NatureOperation:…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame('TK-LYON1-2026-000001', $ticket->numero)
2. $this->assertSame('0.833333', $ticket->lignes->sole()->prix_unitaire_ht)
3. $this->assertSame(['833.33', '0.00', '833.33'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_export_part_vers_une_destination_hors_du_territoire_de_tva_de_l_union`

- **Ligne** : 257
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($this->clientAmericain(), [['produit_id' => $this->produit()->id, 'quantite' => 1]], NatureOperation::Expor…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(StatutFacture::Emise, $facture->statut)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_export_vers_une_destination_de_l_union_ou_francaise_est_refuse`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, "Impossible d'émettre en « Export hors UE expédié par le magasin » : {$manquement}. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.")
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_frais_de_port_d_un_export_se_facturent_sans_tva`

- **Ligne** : 292
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service (fraisAccessoires)` ; aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($this->clientAmericain(), [ ['produit_id' => $this->produit()->id, 'quantite' => 1000], ['service_id' => $p…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['15.00', '0.00', '15.00', '0.00'], [$fraisDePort->montant_ht, $fraisDePort->montant_tva, $fraisDePort->montant_ttc, $fraisDePort->taux_tva])
2. $this->assertSame(['848.33', '0.00', '848.33'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_export_refuse_dit_tout_ce_qui_manque`

- **Ligne** : 311
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service`, `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, 'Impossible d\'émettre en « Export hors UE expédié par le magasin » : indiquez l\'adresse de livraison complète (adresse, code postal, ville et pays) ; « Réparation » : seuls des biens et leurs frais de livraison ou accessoires (port, emballage, assurance) se vendent ainsi ; renseignez le n° de TVA intracommunautaire de la société (Administration de la société > Identité). Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_vers_un_dom_se_paie_au_prix_hors_taxe_avec_sa_mention`

- **Ligne** : 323
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_FORT_DE_FRANCE`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon(Client::factory()->create(), [['produit_id' => $this->produit('49.90')->id, 'quantite' => 3]], NatureOperat…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame('41.583333', $ticket->lignes->sole()->prix_unitaire_ht)
2. $this->assertSame(['124.75', '0.00', '124.75'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
3. $this->assertStringContainsString('Exonération de TVA en application de l&#039;article 294 du Code général des impôts', $this->pdf($ticket))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_vers_un_dom_hors_d_un_departement_d_outre_mer_est_refusee`

- **Ligne** : 346
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_FORT_DE_FRANCE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, "Impossible d'émettre en « Livraison vers un DOM » : {$manquement}. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.")
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_de_martinique_ne_livre_pas_en_exoneration_dans_son_propre_departement`

- **Ligne** : 358
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_FORT_DE_FRANCE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, 'Impossible d\'émettre en « Livraison vers un DOM » : la livraison reste dans le département d\'outre-mer du magasin. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
5. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
6. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
7. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
8. $this->assertEmissionRefusee($export, 'Impossible d\'émettre en « Export hors UE expédié par le magasin » : la livraison reste dans le département d\'outre-mer du magasin. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_entre_la_guadeloupe_et_la_martinique_reste_au_taux_du_magasin`

- **Ligne** : 379
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `magasin()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_FORT_DE_FRANCE`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $produit->id, 'quantite' => 1]], NatureOperation::VenteEnFrance))` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $produit->id, 'quantite' => 1]], NatureOperation::LivraisonDom, [...self::LIVRAI…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($versLaMartinique, 'Impossible d\'émettre en « Livraison vers un DOM » : la Guadeloupe et la Martinique forment un seul territoire de TVA, où la vente reste au taux du magasin. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
5. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
6. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
7. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
8. $this->assertEmissionRefusee($exportVersLaMartinique, 'Impossible d\'émettre en « Export hors UE expédié par le magasin » : la Guadeloupe et la Martinique forment un seul territoire de TVA, où la vente reste au taux du magasin. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
9. $this->assertSame(['100.00', '8.50', '108.50', StatutFacture::Emise], [$commeSurPlace->total_ht, $commeSurPlace->total_tva, $commeSurPlace->total_ttc, $commeSurPlace->statut])
10. $this->assertSame(['0.00', StatutFacture::Emise], [$versLaReunion->total_tva, $versLaReunion->statut])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_intracommunautaire_retient_la_consultation_vies_du_jour`

- **Ligne** : 397
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAllemand()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_BERLIN`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $this->produit('25.00')->id, 'quantite' => 12]], NatureOperation::LivraisonIntra…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['250.00', '0.00', '250.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertSame($consultation->id, $facture->consultation_vies_id)
3. $this->assertSame(['2026-10-12', TransportPar::Magasin], [$facture->date_operation_fin, $facture->transport_par])
4. $this->assertStringContainsString('Exonération de TVA, article 262 ter I du CGI', $this->pdf($facture))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_intracommunautaire_sans_toutes_ses_conditions_est_refusee`

- **Ligne** : 430
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `clientAllemand()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_BERLIN`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, "Impossible d'émettre en « Livraison intracommunautaire à un professionnel » : {$manquement}. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.")
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_intracommunautaire_admet_un_client_d_irlande_du_nord_identifie_en_xi`

- **Ligne** : 440
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_BERLIN`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $this->produit()->id, 'quantite' => 1]], NatureOperation::LivraisonIntracommunau…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(StatutFacture::Emise, $facture->statut)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_verification_vies_invalide_plus_recente_du_meme_jour_refuse_l_exoneration`

- **Ligne** : 456
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAllemand()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_BERLIN`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, 'Impossible d\'émettre en « Livraison intracommunautaire à un professionnel » : le n° de TVA DE123456789 n\'a pas été trouvé valide sur VIES le 09/10/2026. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_verification_vies_valide_plus_recente_du_meme_jour_est_retenue`

- **Ligne** : 471
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAllemand()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_BERLIN`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $this->produit('25.00')->id, 'quantite' => 12]], NatureOperation::LivraisonIntra…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([StatutFacture::Emise, $derniere->id], [$facture->statut, $facture->consultation_vies_id])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_prestation_autoliquidee_se_facture_sans_tva_avec_la_mention_autoliquidation`

- **Ligne** : 483
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service` ; aides : `magasin()`, `clientAllemand()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($client, [['service_id' => Service::factory()->create(['nom' => 'Conseil'])->id, 'prix_unitaire_ttc' => '50…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['500.00', '0.00', '500.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertSame($consultation->id, $facture->consultation_vies_id)
3. $this->assertStringContainsString('Autoliquidation', $this->pdf($facture))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_prestation_autoliquidee_ne_vend_ni_bien_ni_service_au_lieu_fixe_par_la_loi`

- **Ligne** : 496
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service (lieuSpecifique)` ; aides : `magasin()`, `clientAllemand()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, 'Impossible d\'émettre en « Prestation à un professionnel de l\'UE (autoliquidation) » : « Clé USB » : seuls des services se facturent ainsi ; le lieu de « Location de salle » est fixé par la loi (art. 259 A du CGI) : la TVA française s\'applique. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_prestation_autoliquidee_exige_un_client_etabli_dans_un_autre_etat_membre`

- **Ligne** : 524
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (etranger)`, `Service` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, "Impossible d'émettre en « Prestation à un professionnel de l'UE (autoliquidation) » : {$manquements}. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.")
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_prestation_hors_ue_se_facture_sans_tva_avec_sa_mention`

- **Ligne** : 534
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service` ; aides : `magasin()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($this->clientAmericain(), [['service_id' => Service::factory()->create(['nom' => 'Conseil'])->id, 'prix_uni…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['1200.00', '0.00', '1200.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertNull($facture->consultation_vies_id)
3. $this->assertStringContainsString('TVA non applicable – article 259-1° du CGI', $this->pdf($facture))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_prestation_hors_ue_exige_l_identifiant_du_client`

- **Ligne** : 545
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service` ; aides : `magasin()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), NatureOperationRefuseeException::class, $refus) ⟵ NatureOperationTest::assertEmissionRefusee()
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->statut, $brouillon->numero, $brouillon->consultation_vies_id]) ⟵ NatureOperationTest::assertEmissionRefusee()
3. $this->assertSame(0, EnregistrementFiscal::query()->where('document_type', $brouillon->getMorphClass())->count()) ⟵ NatureOperationTest::assertEmissionRefusee()
4. $this->assertEmissionRefusee($brouillon, 'Impossible d\'émettre en « Prestation à un professionnel hors UE » : indiquez le n° de TVA ou un autre identifiant du client sur sa fiche. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_nature_reservee_aux_professionnels_est_refusee_a_un_particulier`

- **Ligne** : 557
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service`, `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $this->brouillon(Client::factory()->create(), [['service_id' => $service->id, 'prix_unitaire_ttc' => '100.00', 'quantite' => 1]], NatureOperation::PrestationHorsUe), LogicException::class, 'Impossible d\'enregistrer en « Prestation à un professionnel hors UE » : cette nature est réservée aux clients professionnels. Choisissez une autre nature.',)
2. $this->assertSame(0, Facture::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_ne_se_reenregistre_pas_dans_une_nature_que_son_client_ne_peut_plus_choisir`

- **Ligne** : 577
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Service` ; aides : `magasin()`, `clientAllemand()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, $lignes, ['nature_operation' => NatureOperation::PrestationUeAutoliquidation])` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client->fresh(), $lignes, ['nature_operation' => NatureOperation::PrestationUeAutoliquidation])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(ModifierDevisAction::class)->handle(self::auteur(), $devis, $client->fresh(), $lignes, ['nature_operation' => NatureOperation::PrestationUeAutoliquidation]), LogicException::class, 'Impossible d\'enregistrer en « Prestation à un professionnel de l\'UE (autoliquidation) » : cette nature est réservée aux clients professionnels. Choisissez une autre nature.',)
2. $this->assertSame([NatureOperation::PrestationUeAutoliquidation, TypeClient::Professionnel], [$devis->nature_operation, $devis->type_client])
3. $this->assertSame(['500.00', '0.00', '500.00'], [$devis->total_ht, $devis->total_tva, $devis->total_ttc])
4. $this->assertThrows(fn () => app(EmettreDevisAction::class)->handle(self::auteur(), $devis), LogicException::class, 'Ce client est devenu particulier depuis l\'enregistrement du brouillon : ouvrez-le et enregistrez-le de nouveau.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_en_franchise_ne_vend_qu_en_france`

- **Ligne** : 616
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `clientAllemand()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_BERLIN`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $this->brouillon($client, [['produit_id' => $produit->id, 'quantite' => 1]], $nature, self::LIVRAISON_BERLIN), LogicException::class, "Impossible d'enregistrer en « {$nature->getLabel()} » : votre société est en franchise en base de TVA, qui couvre aussi ses ventes hors de France. Choisissez « Vente en France ».",)
2. $this->assertSame(0, Facture::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_en_franchise_a_un_client_etranger_ne_porte_que_la_mention_de_franchise`

- **Ligne** : 638
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAllemand()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($this->clientAllemand(), [['produit_id' => $this->produit('49.90')->id, 'quantite' => 3]], NatureOperation:…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['149.70', '0.00', '149.70'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertStringContainsString('TVA non applicable, art. 293 B du CGI', $pdf)
3. $this->assertStringNotContainsString($exoneration, $pdf)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_dans_l_union_ne_change_pas_la_franchise_de_la_societe`

- **Ligne** : 659
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Fournisseur`, `Client` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Clé USB', 'prix_vente_ttc' => '12.00', 'taux_tva' => 20, 'suivi_stock' => false], '…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon(Client::factory()->create(), [['produit_id' => $cle->id, 'quantite' => 2]], NatureOperation::VenteEnFrance))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(RegimeTva::FranchiseEnBase, $magasin->societe()->firstOrFail()->regime_tva)
2. $this->assertSame(['24.00', '0.00', '24.00'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
3. $this->assertStringContainsString('TVA non applicable, art. 293 B du CGI', $this->pdf($ticket))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_revenu_en_vente_en_france_reprend_la_tva_et_oublie_sa_livraison`

- **Ligne** : 679
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $client, [['produit_id' => $produit->id, 'quantite' => 1000]], ['nature_operation' => NatureOperation::VenteEnFr…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(NatureOperation::VenteEnFrance, $brouillon->nature_operation)
2. $this->assertSame([null, null, null], [$brouillon->livraison_pays, $brouillon->livraison_ville, $brouillon->transport_par])
3. $this->assertSame(['833.33', '166.67', '1000.00'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_ne_melange_pas_des_factures_de_natures_differentes`

- **Ligne** : 693
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $produit->id, 'quantite' => 1]], NatureOperation::VenteEnFrance))` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $produit->id, 'quantite' => 1]], NatureOperation::ExportHorsUe, self::LIVRAISON_…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $enFrance->lignes->sole()->id, 'quantite' => 1], ['ligne_facture_id' => $export->lignes->s…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CreerAvoirAction::class)->handle(self::auteur(), $client, [['ligne_facture_id' => $enFrance->lignes->sole()->id, 'quantite' => 1], ['ligne_facture_id' => $export->lignes->sole()->id, 'quantite' => 1],]), InvalidArgumentException::class, 'Un avoir ne mélange pas des factures de natures d\'opération différentes : faites un avoir par nature.')
2. $this->assertSame(0, Avoir::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_un_export_reprend_sa_nature_et_se_calcule_comme_lui`

- **Ligne** : 713
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $this->produit()->id, 'quantite' => 1000]], NatureOperation::ExportHorsUe, self:…` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $export->lignes->sole()->id, 'quantite' => 500]], 'Retour partiel')` ; `app(AvoirPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(NatureOperation::ExportHorsUe, $avoir->nature_operation)
2. $this->assertSame(['416.67', '0.00', '416.67'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
3. $this->assertSame(['0.00', '20.00'], [$avoir->lignes->sole()->taux_tva, $avoir->lignes->sole()->taux_tva_du_prix])
4. $this->assertStringContainsString('Exonération de TVA, article 262 I du CGI', app(AvoirPdfGenerator::class)->html($avoir))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_un_export_a_un_particulier_se_calcule_comme_sa_vente`

- **Ligne** : 733
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillon($client, [['produit_id' => $this->produit()->id, 'quantite' => 1000]], NatureOperation::ExportHorsUe, self:…` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 500]], 'Retour partiel')` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 500]], 'Retour du reste')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['416.67', '0.00', '416.67'], [$premier->total_ht, $premier->total_tva, $premier->total_ttc])
2. $this->assertSame(['416.66', '0.00', '416.66'], [$dernier->total_ht, $dernier->total_tva, $dernier->total_ttc])
3. $this->assertSame(0, $ligne->fresh()->quantiteCreditableRestante())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_d_export_imprime_sa_mention_et_sa_livraison_sans_prix_ttc`

- **Ligne** : 748
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $this->clientAmericain(), [['produit_id' => $this->produit()->id, 'quantite' => 1000]], ['nature_operation' => NatureOperati…` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['833.33', '0.00', '833.33'], [$devis->total_ht, $devis->total_tva, $devis->total_ttc])
2. $this->assertStringContainsString('Exonération de TVA, article 262 I du CGI', $pdf)
3. $this->assertStringContainsString('1 Main Street', $pdf)
4. $this->assertStringNotContainsString('PU TTC', $pdf)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_tiree_d_un_devis_d_export_garde_sa_nature_et_sa_livraison`

- **Ligne** : 761
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `clientAmericain()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_NEW_YORK`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $this->clientAmericain(), [['produit_id' => $this->produit()->id, 'quantite' => 1000]], ['nature_operation' => NatureOperati…` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), app(EmettreDevisAction::class)->handle(self::auteur(), $devis))` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(NatureOperation::ExportHorsUe, $facture->nature_operation)
2. $this->assertSame(['1 Main Street', '10001', 'New York', 'US', '2026-10-20', TransportPar::Magasin], [$facture->livraison_adresse, $facture->livraison_code_postal, $facture->livraison_ville, $facture->livraison_pays, $facture->date_operation_fin, $facture->transport_par])
3. $this->assertSame(['833.33', '0.00', '833.33'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
4. $this->assertSame('20.00', $facture->lignes->sole()->taux_tva_du_prix)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
