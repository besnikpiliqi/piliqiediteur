# `tests/Feature/Facturation/ExonerationNonProuveeTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (13)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 108 ; sorts : adapter 13

## `test_un_export_sans_preuve_au_150e_jour_se_regularise_a_la_tva_francaise_au_meme_prix_ttc`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)` ; `app(RegularisationDUneExoneration::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertSame([MotifDeRegularisation::ExonerationNonProuvee, '500.00', '0.00', $mention], [$avoir->motif_regularisation, (string) $avoir->total_ttc, (string) $avoir->total_tva, $avoir->mentionDeRegularisation()])
4. $this->assertSame('Régularisation de la facture '.$export->numero.' : preuve de sortie non reçue', $avoir->motif)
5. $this->assertSame([(string) $magasin->societe->siren, (string) $magasin->siret], [$avoir->emetteur()->siren, $avoir->emetteur()->siret])
6. $this->assertContains($mention, PiedDePage::pour($avoir, $avoir->emetteur())->lignes)
7. $this->assertSame([NatureOperation::VenteEnFrance, $export->id, StatutFacture::Payee], [$rectificative->nature_operation, $rectificative->facture_rectifiee_id, $rectificative->statut])
8. $this->assertSame(['500.00', '416.67', '83.33'], [(string) $rectificative->total_ttc, (string) $rectificative->total_ht, (string) $rectificative->total_tva])
9. $this->assertSame([$produit->id, 1, '500.00', '20.00', '416.67', '83.33', '500.00'], [$ligne->produit_id, $ligne->quantite, (string) $ligne->prix_unitaire_ttc, (string) $ligne->taux_tva, (string) $ligne->montant_ht, (string) $ligne->montant_tva, (string) $ligne->montant_ttc])
10. $this->assertSame([0, 0], [$export->fresh()->resteDuEnCentimes(), $rectificative->resteDuEnCentimes()])
11. $this->assertSame([4, $mouvements], [$produit->fresh()->stock_quantite, MouvementStock::query()->count()])
12. $this->assertContains(sprintf(MentionsFiscales::RECTIFICATIVE, $export->numero, '02/10/2026'), $rectificative->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['mentions'])
13. $this->assertSame($mention, $avoir->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['regularisation'])
14. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin->fresh())->anomalies())
15. $this->assertSame(['avoir' => $avoir->numero, 'facture' => $export->numero, 'facture_rectificative' => $rectificative->numero, 'total_ttc' => 50000, 'total_tva' => 8333], $audit->nouvelles_valeurs)
16. $this->assertFalse($export->fresh()->attendUnePreuve())
17. $this->assertSame(RegularisationDUneExoneration::REFUS_DEJA_REGULARISEE, app(RegularisationDUneExoneration::class)->refus($export->fresh(), '2027-03-01'))
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avant_le_150e_jour_la_regularisation_est_refusee`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-02-28 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertThrows(fn () => $this->regulariser($magasin, $export), LogicException::class, sprintf(RegularisationDUneExoneration::REFUS_TROP_TOT, '01/03/2027'))
4. $this->assertSame([0, 1], [Avoir::query()->count(), Facture::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_dont_la_preuve_de_sortie_est_enregistree_ne_se_regularise_pas`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AjouterPreuveOperationAction::class)` ; `->handle(self::responsableDeTest($magasin), $export, TypePreuve::Mrn, '26FR000000123456E1', '2026-10-02', 'Douane')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertThrows(fn () => $this->regulariser($magasin, $export), LogicException::class, RegularisationDUneExoneration::REFUS_PREUVE_RECUE)
4. $this->assertSame([0, 1], [Avoir::query()->count(), Facture::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_en_france_ne_se_regularise_pas`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, Client::factory()->professionnel()->create(), [['produit_id' => $this->pr…` ; `app(CreerFactureAction::class)` ; `->handle($responsable, Client::factory()->professionnel()->create(), [['produit_id' => $this->produit(5)->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->regulariser($magasin, $vente), LogicException::class, RegularisationDUneExoneration::REFUS_NATURE)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ne_regularise_pas`

- **Ligne** : 157
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertThrows(fn () => $this->regulariser($magasin, $export, $this->proprietaireDe($magasin)), AuthorizationException::class)
4. $this->assertSame([0, 1], [Avoir::query()->count(), Facture::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_qui_ne_vend_pas_ne_regularise_pas`

- **Ligne** : 171
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertThrows(fn () => $this->regulariser($magasin, $export, $observateur), AuthorizationException::class)
4. $this->assertSame([0, 1], [Avoir::query()->count(), Facture::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_repetee_rend_la_meme_facture_sans_doublon`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `responsableDeTest()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertSame([$premiere->id, 1, 3], [$repetee->id, Avoir::query()->count(), Facture::query()->count()])
4. $this->assertThrows(fn () => $this->regulariser($magasin, $autre, jeton: $jeton), LogicException::class, ActionsUniques::REFUS)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_impayee_reste_due_sur_sa_facture_rectificative`

- **Ligne** : 206
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertSame([0, 50000], [$export->fresh()->resteDuEnCentimes(), $rectificative->resteDuEnCentimes()])
4. $this->assertSame(StatutFacture::Emise, $rectificative->statut)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_ticket_d_un_particulier_se_regularise_par_un_ticket_rectificatif`

- **Ligne** : 223
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `magasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $client, [['produit_id' => Produit::factory()->create(['prix_vente_ttc' =…` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 65, 'taux_tva' => 20, 'suivi_stock' => false])->id,…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame('216.67', (string) $ticket->total_ttc)
3. $this->assertSame(['216.67', '180.56', '36.11', 4, '54.17'], [(string) $rectificatif->total_ttc, (string) $rectificatif->total_ht, (string) $rectificatif->total_tva, $ligne->quantite, (string) $ligne->prix_unitaire_ttc])
4. $this->assertContains(sprintf(MentionsFiscales::TICKET_RECTIFICATIF, $ticket->numero, '02/10/2026'), $rectificatif->enregistrementDeVente()->firstOrFail()->contenuSigne()['donnees']['contexte']['mentions'])
5. $this->assertSame('Avoir de régularisation : preuve de sortie non reçue pour le ticket n° '.$ticket->numero, Avoir::query()->sole()->mentionDeRegularisation())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_rectificative_d_un_export_de_nombreux_articles_retombe_sur_son_ht`

- **Ligne** : 257
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `magasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(MentionsFiscales::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['833.33', '83333.33'], [(string) $centArticles->total_ttc, (string) $dixMilleArticles->total_ttc])
3. $this->assertSame([$quantite, $ht, $tva, $ttc, $prixUnitaireHt, '8.33'], [$ligne->quantite, (string) $ligne->montant_ht, (string) $ligne->montant_tva, (string) $ligne->montant_ttc, (string) $ligne->prix_unitaire_ht, (string) $ligne->prix_unitaire_ttc])
4. $this->assertSame($calculateur->enCentiemes($ht) * 10_000, $quantite * $calculateur->enMillioniemes($ligne->prix_unitaire_ht))
5. $this->assertLessThanOrEqual($quantite / 2, abs($calculateur->enCentiemes($ttc) - $quantite * $calculateur->enCentiemes($ligne->prix_unitaire_ttc)))
6. $this->assertSame(694, $calculateur->prixUnitaireHtAffiche($calculateur->enCentiemes($ligne->prix_unitaire_ttc), $calculateur->enCentiemes($ligne->taux_tva_du_prix)))
7. $this->assertStringEndsWith('Le PU HT affiché est celui d\'un article : prix TTC moins sa TVA arrondie au centime (9,99 € TTC à 20 % : 8,32 € HT). La quantité × ce prix peut différer de quelques centimes du total HT de la ligne, calculé sur toute la quantité.', (string) app(MentionsFiscales::class)->calcul($rectificative))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_responsable_regularise_depuis_la_fiche_de_la_vente`

- **Ligne** : 287
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-02-28 23:30:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $export->getRouteKey()])` ; `->callAction('regulariserLExoneration')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. ->assertActionHidden('regulariserLExoneration')
4. ->assertActionHidden('regulariserLExoneration')
5. $this->assertSame(0, Avoir::query()->count())
6. ->assertActionVisible('regulariserLExoneration')
7. $page->assertRedirect(FactureResource::getUrl('view', ['record' => $rectificative]))
8. $this->assertSame(['416.67', '83.33'], [(string) $rectificative->total_ht, (string) $rectificative->total_tva])
9. ->assertActionHidden('regulariserLExoneration')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_a_faire_et_la_liste_filtree_montrent_l_exoneration_non_prouvee`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `responsableDeTest()`, `proprietaireDe()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-02-28 23:30:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-03 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertNull($this->chose($responsable, $magasin, 'exonerations_non_prouvees'))
4. $this->assertSame([UrgenceAFaire::Rouge, 1, false, 'Régulariser', FactureResource::getUrl('view', ['record' => $export]), '2026-10-02'], [$pourLeResponsable?->urgence, $pourLeResponsable?->nombre, $pourLeResponsable?->aSurveiller, $pourLeResponsable?->bouton, $pourLeResponsable?->url, $pourLeResponsable?->date])
5. $this->assertSame('1 vente hors de France sans preuve de sortie 150 jours après sa date : '.$export->numero.', Acme Inc..', $pourLeResponsable?->phrase)
6. $this->assertNotNull($this->chose($responsable, $magasin, 'preuves'))
7. $this->assertSame([true, 'Voir'], [$pourLeProprietaire?->aSurveiller, $pourLeProprietaire?->bouton])
8. $this->assertSame([2, FactureResource::urlDesExonerationsNonProuvees()], [$this->chose($responsable, $magasin, 'exonerations_non_prouvees')?->nombre, $this->chose($responsable, $magasin, 'exonerations_non_prouvees')?->url])
9. ->assertCanSeeTableRecords([$export, $seconde])
10. ->assertTableColumnStateSet('a_faire', ['À encaisser', 'En retard', 'Preuve à fournir', 'Exonération non prouvée'], $export)
11. $this->assertNull($this->chose($responsable, $magasin, 'exonerations_non_prouvees'))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_a_faire_ne_propose_pas_de_regulariser_dans_un_magasin_qui_ne_peut_pas_vendre`

- **Ligne** : 363
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-03-01 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cocherLAssujettiUnique($magasin, true)` ; `Livewire::test(ViewFacture::class, ['record' => $export->getRouteKey()])` ; `$this->cocherLAssujettiUnique($magasin, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ExonerationNonProuveeTest::exportDe500Euros() → ExonerationNonProuveeTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['500.00', '0.00'], [(string) $export->total_ttc, (string) $export->total_tva]) ⟵ ExonerationNonProuveeTest::exportDe500Euros()
3. $this->assertSame([UrgenceAFaire::Rouge, false, 'Voir', FactureResource::getUrl('view', ['record' => $export])], [$chose?->urgence, $chose?->aSurveiller, $chose?->bouton, $chose?->url])
4. $this->assertSame('L\'exonération se régularise : un avoir sans retour en stock, puis une facture à la TVA française au même prix TTC. '.Magasin::REFUS_ASSUJETTI_UNIQUE, $chose?->precision)
5. ->assertActionHidden('regulariserLExoneration')
6. $this->assertSame(['Régulariser', 'L\'exonération se régularise : un avoir sans retour en stock, puis une facture à la TVA française au même prix TTC.'], [$chose?->bouton, $chose?->precision])
7. ->assertActionVisible('regulariserLExoneration')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
