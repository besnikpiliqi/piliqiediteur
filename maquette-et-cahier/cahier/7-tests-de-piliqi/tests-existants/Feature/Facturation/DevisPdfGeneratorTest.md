# `tests/Feature/Facturation/DevisPdfGeneratorTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (8)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 35 ; sorts : adapter 6, garder 2

## `test_genere_un_pdf_nomme_d_apres_le_numero_du_devis`

- **Ligne** : 26
- **Sort** : garder
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertStringStartsWith('%PDF', $generateur->generer($devis)->output())
2. $this->assertSame("devis-{$devis->numero}.pdf", $generateur->nomFichier($devis))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_reprend_les_mentions_les_lignes_la_tva_par_taux_et_la_validite`

- **Ligne** : 42
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertStringContainsString($attendu, $html)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_imprime_le_nom_et_les_identifiants_de_la_fiche_du_jour`

- **Ligne** : 68
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertStringContainsString('<td class="bloc"><div class="titre">Établi pour</div><strong>Marc Nouveau</strong><br>SIREN : 111222333<br></td>', $this->compacte(app(DevisPdfGenerator::class)->html($devis->load('client', 'lignes', 'magasin'))),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_tout_devis_explique_le_calcul_de_ses_lignes_et_se_reimprime_tel_qu_etabli`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), $client, [['produit_id' => Produit::factory()->create()->id, 'quantite'…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => Produit::factory()->create()->id, 'quantite' => 1]])` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertStringContainsString(e($calcul.' Le PU HT affiché est celui d\'un article : prix TTC moins sa TVA arrondie au centime (9,99 € TTC à 20 % : 8,32 € HT). La quantité × ce prix peut différer de quelques centimes du total HT de la ligne, calculé sur toute la quantité. Le PU HT exact, écrit sous chaque article, est celui de la facture électronique : la quantité × ce prix retombe sur le total HT de la ligne à quelques centimes près.'), app(DevisPdfGenerator::class)->html($devisProfessionnel->load('client', 'lignes', 'magasin')),)
2. $this->assertStringContainsString('<div class="note-calcul">'.e($calcul).'</div>', $renduParticulier)
3. $this->assertStringContainsString('<td class="bloc"><div class="titre">Établi pour</div><strong>Jean Ancien</strong><br></td>', $renduParticulier)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_un_devis_modifie_depuis_son_envoi_le_presente_comme_un_brouillon`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $client, $lignes, ['date_validite' => '2026-12-31'])` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString("{$devis->numero} (brouillon, modifié depuis son envoi)", $html)
2. $this->assertStringNotContainsString('Émis le', $html)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_un_devis_est_une_page_a4_numerotee`

- **Ligne** : 138
- **Sort** : garder
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DevisPdfGenerator::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['0.000 0.000 595.280 841.890'], array_column($pages, 'format'))
2. $this->assertContains('Page 1 sur 1', array_column($pages[0]['textes'], 'texte'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_a_un_professionnel_imprime_les_colonnes_ht_et_un_devis_a_un_particulier_les_colonnes_ttc`

- **Ligne** : 154
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => Produit::factory()->cre…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => Produit::factory()->create(['reference' => 'ECR-15', 'nom' => 'Écran 15 pouc…` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertStringContainsString('<th class="montant">Qté</th><th class="montant">PU HT</th><th class="montant">Rem.</th><th class="montant">TVA</th><th class="montant">Total HT</th>', $tableau($professionnel))
2. $this->assertStringContainsString('<td>Écran 15 pouces<span class="sous">PU HT exact : 100,000000 €</span></td><td class="montant">2</td><td class="montant">100,00 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">200,00 €</td>', $tableau($professionnel))
3. $this->assertStringContainsString('<th class="montant">Qté</th><th class="montant">PU TTC</th><th class="montant">Rem.</th><th class="montant">TVA</th><th class="montant">Total TTC</th>', $tableau($particulier))
4. $this->assertStringContainsString('<td class="reference">ECR-15</td><td>Écran 15 pouces</td><td class="montant">2</td><td class="montant">120,00 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">240,00 €</td>', $tableau($particulier))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identite_de_la_societe_les_conditions_et_les_mentions_sont_dans_le_pied_de_page`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin (avecLaSociete)`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete(['raison_sociale' => 'Martin et Fils', 'siren' => '121212120', 'regime_tva' => RegimeTva::FranchiseEnBase])->…` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), [ ['produit_id' => Produi…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [ ['produit_id' => Produit::factory()->create()->id, 'quantite' => 1], ], ['co…` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertStringStartsWith('<div class="identite">Martin et Fils ', $pied)
2. $this->assertStringContainsString(' · SIREN : 121212120 · ', $pied)
3. $this->assertStringEndsWith('</div><div class="pied">Acompte de 30 % à la commande.</div><div class="pied">TVA non applicable, art. 293 B du CGI', $pied)
4. $this->assertStringContainsString('<div class="remarque">Livraison sous huit jours.</div>', $html)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
