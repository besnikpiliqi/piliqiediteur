# `tests/Feature/Charges/EtatDesChargesTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (15)
- **Objet** : Charges et TVA de la société.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 173 ; sorts : adapter 15

## `test_le_tableau_porte_l_etat_le_nombre_et_le_ttc_de_chaque_case_et_les_totaux`

- **Ligne** : 100
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EtatDesCharges::class)` ; `->keys()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(['nombre' => 2, 'etat' => EtatDeLaCharge::AValider, 'ttc' => 264000], self::case($lignes->get('piliqi:loyer'), '2026-05'), 'La case de mai : deux loyers, l\'état le moins avancé, et leur TTC additionné.')
5. $this->assertSame(['nombre' => 1, 'etat' => EtatDeLaCharge::PieceSansChiffres, 'ttc' => null], self::case($lignes->get('piliqi:electricite'), '2026-04'), 'Une pièce sans chiffres n\'a pas de TTC : « — ».')
6. $this->assertSame(['nombre' => 1, 'etat' => EtatDeLaCharge::Renvoyee, 'ttc' => 12000], self::case($lignes->get('piliqi:fournitures'), '2026-03'))
7. $this->assertSame(['nombre' => 1, 'etat' => EtatDeLaCharge::AValider, 'ttc' => 1200], self::case($lignes->get('piliqi:fournitures'), '2026-02'))
8. $this->assertSame(264000, $lignes->get('piliqi:loyer')['total'] ?? null)
9. $this->assertSame(13200, $lignes->get('piliqi:fournitures')['total'] ?? null)
10. $this->assertSame(EtatDeLaCharge::Renvoyee, $lignes->get('piliqi:fournitures')['dernier_etat'] ?? null, 'Le dernier état d\'un type est celui de sa case du dernier mois qui en a une.')
11. $this->assertSame(['2026-02' => 1200, '2026-03' => 12000, '2026-04' => 0, '2026-05' => 264000], array_intersect_key($contenu->totauxDuMois, array_flip(['2026-02', '2026-03', '2026-04', '2026-05'])))
12. $this->assertSame(277200, $contenu->total)
13. $this->assertSame(['piliqi:loyer', 'piliqi:electricite', 'piliqi:fournitures'], $lignes->keys()->all(), 'Les lignes de la page : les types habituels (loyer, électricité), puis ceux qui ont une charge, dans l\'ordre de la liste de PILIQI.')
14. $this->assertCount(5, $contenu->charges)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_suit_la_vue_et_le_tableau_reste_celui_de_la_page`

- **Ligne** : 118
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EtatDesCharges::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertEqualsCanonicalizing([$this->charges['loyer_societe']->getKey(), $this->charges['electricite_paris']->getKey(), $this->charges['formule']->getKey()], array_map(fn (Charge $charge): int => (int) $charge->getKey(), $contenu->charges), 'La vue « À valider » : les charges à valider et les pièces sans chiffres.',)
5. $this->assertSame(277200, $contenu->total, 'Le tableau, comme sur la page, ne suit pas la vue.')
6. $this->assertSame(['2026-02', '2026-02', '2026-04', '2026-05'][0], $contenu->charges[0]->mois_tva, 'Triées par mois de TVA.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_a_l_horizontale_porte_les_trois_parties`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CalculateurLigne::class)` ; `app(TvaDeLaPeriode::class)` ; `app(EtatDesCharges::class)` ; `app(EtatDesChargesEnPdf::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertStringContainsString($attendu, $html, "Le PDF montre « {$attendu} ».")
5. $this->assertStringContainsString('.pc-'.$etat->value.' { background: #'.$etat->couleursImprimees()['fond'], $html, 'Chaque état a sa pastille colorée.')
6. $this->assertStringContainsString('<span class="pc pc-a_valider">! 2</span>', $html, 'La case de mai : le symbole et le nombre de ses charges.')
7. $this->assertStringStartsWith('%PDF-', $pdf)
8. $this->assertMatchesRegularExpression('#/MediaBox \[0(\.0+)? 0(\.0+)? 841\.8\d* 595\.2\d*\]#', $pdf, 'Une page A4 à l\'horizontale.')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_tva_en_franchise_en_base_le_pdf_dit_non_applicable`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->changerLeRegime(RegimeTva::FranchiseEnBase)` ; `app(EtatDesCharges::class)` ; `app(EtatDesChargesEnPdf::class)` ; `$this->changerLeRegime(null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertStringContainsString('Aucune TVA à afficher : la société est en franchise en base.', $html)
5. $this->assertStringNotContainsString('TVA à payer', $html)
6. $this->assertStringContainsString('Le régime de TVA de la société n&#039;est pas encore choisi : aucune TVA à afficher.', app(EtatDesChargesEnPdf::class)->html($contenu))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_excel_ecrit_des_nombres_des_dates_des_couleurs_et_desamorce_les_formules`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->changerLeRegime(RegimeTva::FranchiseEnBase)` ; `app(EtatDesCharges::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (25) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(['Tableau', 'Liste des charges', 'TVA par mois'], array_keys($feuilles))
5. $this->assertSame('État des charges — année 2026 · Toute la société et tous les magasins · Toutes les charges', $tableau[0][0])
6. $this->assertIsNotString($loyer[5] ?? null, 'Le TTC d\'une case est un vrai nombre.')
7. $this->assertEquals(2640, $loyer[5] ?? null)
8. $this->assertEquals(2640, $loyer[13] ?? null, 'La colonne « Total TTC ».')
9. $this->assertSame('À valider', $loyer[14] ?? null, 'La colonne « Dernier état ».')
10. $this->assertSame('◦', $electricite[4] ?? null, 'Une pièce sans chiffres : « ◦ ».')
11. $this->assertSame(['Mois de TVA', 'Type', 'Magasin', 'Fournisseur', 'N° de la pièce', 'Date de la pièce', 'Date de paiement', 'HT', 'TVA', 'TTC', 'TVA déductible', 'Autoliquidation', 'Origine', 'État', 'Validée par', 'Validée le', 'Motif du renvoi'], $liste[0])
12. $this->assertSame('\'=HYPERLINK("http://exemple.invalid")', $formule[3] ?? null, 'Un texte qui commence comme une formule est écrit comme texte, précédé d\'une apostrophe.')
13. $this->assertSame('\'+33', $formule[4] ?? null)
14. $this->assertInstanceOf(DateTimeInterface::class, $formule[5] ?? null)
15. $this->assertSame('2026-02-05', ($formule[5] ?? null)?->format('Y-m-d'))
16. $this->assertEquals([1000, 200, 1200, 200], array_slice($loyerDeLyon, 7, 4))
17. $this->assertSame(['Lyon', 'Validée', '20/05/2026'], [$loyerDeLyon[2] ?? null, $loyerDeLyon[13] ?? null, ($loyerDeLyon[15] ?? null)?->format('d/m/Y')])
18. $this->assertSame('Pièce illisible', $renvoyee[16] ?? null)
19. $this->assertSame([['Aucune TVA à afficher : la société est en franchise en base.']], $feuilles['TVA par mois'])
20. $this->assertStringContainsString($etat->couleursImprimees()['fond'], $zip['xl/styles.xml'], "Le fond de l'état « {$etat->getLabel()} ».")
21. $this->assertStringNotContainsString('<f>', $zip['xl/worksheets/sheet1.xml'].$zip['xl/worksheets/sheet2.xml'].$zip['xl/worksheets/sheet3.xml'], 'Aucune formule dans le classeur.')
22. $this->assertStringContainsString('<autoFilter ref="A1:Q6"/>', $zip['xl/worksheets/sheet2.xml'], 'Le filtre automatique sur la liste.')
23. $this->assertStringContainsString('ySplit="1"', $zip['xl/worksheets/sheet2.xml'], 'La ligne des titres figée.')
24. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
25. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_par_mois_est_celle_de_la_page`

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->set('moisDeLaTva', '2026-05')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(StreamedResponse::class, $reponse)
5. $this->assertNotNull($tvaDeLaPage)
6. $this->assertEquals([$montants->collectee(), $montants->deductibleDesAchats, $montants->deductibleDesChargesValidees, $montants->reelle(), $montants->deductibleDesChargesAValider, $montants->estimee()], array_map(fn (mixed $valeur): int => (int) round(((float) $valeur) * 100), array_slice($mai, 1, 6)), 'La TVA de mai de l\'état est celle que la page montre pour mai.')
7. $this->assertSame([20000, 24000], [$montants->deductibleDesChargesValidees, $montants->deductibleDesChargesAValider])
8. $this->assertSame(['Janvier 2026', 'Février 2026', 'Mars 2026', 'Avril 2026', 'Mai 2026', 'Juin 2026', 'Juillet 2026', 'Août 2026', 'Septembre 2026', 'Octobre 2026', 'Novembre 2026', 'Décembre 2026'], array_column(array_slice($feuilles['TVA par mois'], 1, 12), 0), 'Une ligne par mois de la période, sous les titres.',)
9. $this->assertContains(['Document de travail, n\'est pas une déclaration de TVA.'], $feuilles['TVA par mois'])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_etat_porte_le_report_du_credit_de_tva_comme_la_page`

- **Ligne** : 264
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-06-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `app(CalculateurLigne::class)` ; `app(PerimetreDesGraphiques::class)` ; `app(TvaDeLaPeriode::class)` ; `app(EtatDesChargesEnPdf::class)` ; `app(EtatDesCharges::class)` ; `->set('magasinFiltre', (string) $this->lyon->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(StreamedResponse::class, $reponse)
5. $this->assertSame(['Mois', 'TVA collectée', 'Déductible des achats', 'Déductible des charges validées', 'TVA du mois (réelle)', 'TVA des charges à valider', 'TVA du mois (estimation)', 'Crédit reporté de la période d\'avant', 'TVA à payer', 'Crédit de TVA à reporter', 'Estimation après le report (négative : crédit à reporter)'], $tva[0])
6. $this->assertEquals(['Mai 2026', 0, 0, 200, -200, 240, -440, 0, 0, 200, -440], $ligne('Mai 2026'), 'Mai : sans crédit déclaré, la chaîne part de zéro ; 200,00 € de crédit réel, 440,00 € estimés.')
7. $this->assertEquals(['Juin 2026', 0, 0, 0, 0, 0, 0, 200, 0, 200, -440], $ligne('Juin 2026'), 'Juin reprend le crédit de mai, dans la réelle comme dans l\'estimation.')
8. $this->assertSame([], $sansVide(array_slice($ligne('Avril 2026'), 7)), 'Avril vient avant l\'arrivée de la société : pas de report.')
9. $this->assertSame([], $sansVide(array_slice($ligne('Juillet 2026'), 7)), 'Juillet est à venir : pas de report.')
10. $this->assertContains([TextesDuCreditDeTva::SANS_LES_REMBOURSEMENTS], $tva)
11. $this->assertStringContainsString($attendu, $html, "Le PDF montre « {$attendu} ».")
12. $this->assertInstanceOf(StreamedResponse::class, $reponse)
13. $this->assertSame(['Mois', 'TVA collectée', 'Déductible des achats', 'Déductible des charges validées', 'TVA à payer (réelle)', 'TVA des charges à valider', 'TVA à payer (estimation)'], $tvaDeLyon[0])
14. $this->assertContains([TextesDuCreditDeTva::SANS_LE_REPORT], $tvaDeLyon)
15. $this->assertNotContains([TextesDuCreditDeTva::SANS_LES_REMBOURSEMENTS], $tvaDeLyon)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_trimestriel_le_trimestre_est_le_meme_quel_que_soit_le_mois_choisi`

- **Ligne** : 312
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->set('moisDeLaTva', $mois)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNotNull($tva)
5. $this->assertNotNull($periode, "Le report se lit pour {$mois}.")
6. $this->assertSame(['2026-07', -70000, 20000, 0, 90000, -114000], [$periode->periode, $periode->reelle->tva, $periode->reelle->creditReporte, $periode->reelle->aPayer, $periode->reelle->creditAReporter, $periode->estimee->signe()], "Le 3e trimestre vu depuis {$mois} : sa TVA, le crédit du 2e trimestre, rien à payer, 900,00 € à reporter.",)
7. $page->assertSee('TVA du trimestre après le report du crédit : 3e trimestre 2026')
8. ->assertSee('TVA du trimestre '.TextesDuCreditDeTva::euros(-70000).' − crédit reporté '.TextesDuCreditDeTva::euros(20000).' = '.TextesDuCreditDeTva::euros(90000).' de crédit à reporter.')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_etat_d_un_exercice_qui_finit_en_aout_ne_coupe_pas_le_trimestre`

- **Ligne** : 343
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('societes')` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->set('periode', 'exercice:2026')` ; `->set('moisDeLaTva', '2026-08')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(StreamedResponse::class, $reponse)
5. $this->assertSame(['Septembre 2025', 'Août 2026'], [$tva[1][0] ?? null, $tva[12][0] ?? null], 'Les douze mois de l\'exercice.')
6. $this->assertEquals(['Juin 2026', 0, 0, 0, 0, 0, 0, 0, 0, 200, -440], $ligne('Juin 2026'), 'Juin ferme le 2e trimestre : 200,00 € de crédit à reporter, 440,00 € estimés.')
7. $this->assertEquals(['Juillet 2026', 600, 0, 0, 600, 0, 600], $sansVide($ligne('Juillet 2026')), 'Juillet n\'a que sa TVA du mois.')
8. $this->assertEquals(['Août 2026', 0, 0, 300, -300, 0, -300], $sansVide($ligne('Août 2026')), 'Août ne ferme pas le 3e trimestre : ni crédit reporté, ni TVA à payer, ni crédit à reporter.')
9. $this->assertContains(['Le 3e trimestre 2026 se termine après cette période : sa TVA à payer et son crédit à reporter se lisent dans la période suivante.'], $tva)
10. $this->assertNotNull($tvaDAout)
11. $this->assertSame([-70000, 90000], [$periode?->reelle->tva, $periode?->reelle->creditAReporter], 'La page, sur août, compte tout le 3e trimestre, septembre compris.')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fichier_se_telecharge_en_piece_jointe_et_s_inscrit_au_journal_d_audit_sans_son_contenu`

- **Ligne** : 393
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->set('vue', 'a_valider')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(StreamedResponse::class, $reponse)
5. $this->assertSame(['Content-Type', 'X-Content-Type-Options', 'Cache-Control', 'Content-Disposition'], array_keys($attendus))
6. $this->assertSame(['application/pdf', 'nosniff', 'no-store, private', $attendus['Content-Disposition']], array_map(fn (string $entete): ?string => $reponse->headers->get($entete), array_keys($attendus)))
7. $this->assertStringStartsWith('attachment; filename=', (string) $reponse->headers->get('Content-Disposition'))
8. $this->assertStringStartsWith('%PDF-', self::contenuDe($reponse))
9. $this->assertSame($this->proprietaire->getKey(), $entree->auteur_id)
10. $this->assertNull($entree->magasin_id, 'Un état de toute la société s\'inscrit au journal de la société.')
11. $this->assertEquals(['periode' => ['du' => '2026-01', 'au' => '2026-12', 'libelle' => 'Année 2026'], 'vue' => 'a_valider', 'magasin' => null, 'format' => 'pdf', 'nombre_charges' => 3,], $entree->nouvelles_valeurs, 'Ses filtres, son format et le nombre de ses charges.')
12. $this->assertStringNotContainsString('Bailleur', (string) json_encode($entree->nouvelles_valeurs), 'Jamais le contenu de l\'état.')
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_format_inconnu_est_refuse_sans_rien_produire_ni_inscrire`

- **Ligne** : 420
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->call('telechargerLEtat', 'docx')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertNoFileDownloaded()
5. ->assertNotified('Ce format n\'existe pas : rien n\'a été téléchargé.')
6. $this->assertFalse(EntreeAudit::query()->withoutGlobalScopes()->where('action', ActionAuditee::EtatDesChargesTelecharge->value)->exists())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fichier_d_un_responsable_ne_contient_que_les_charges_de_son_magasin`

- **Ligne** : 432
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::MAGASIN])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(StreamedResponse::class, $reponse)
5. $this->assertEqualsCanonicalizing(['Bailleur de Lyon', 'Papeterie du centre', '\'=HYPERLINK("http://exemple.invalid")'], array_column(array_slice($feuilles['Liste des charges'], 1), 3), 'Ni la charge de « Toute la société », ni celle de Paris.')
6. $this->assertSame('État des charges — année 2026 · Lyon · Toutes les charges', $feuilles['Tableau'][0][0] ?? null)
7. $this->assertSame($this->lyon->getKey(), EntreeAudit::query()->withoutGlobalScopes()->where('action', ActionAuditee::EtatDesChargesTelecharge->value)->sole()->magasin_id, 'L\'état d\'un seul magasin s\'inscrit au journal de ce magasin.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_n_a_que_les_magasins_que_le_client_lui_ouvre_et_s_inscrit_chez_le_client`

- **Ligne** : 446
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaire, $lien, $lien->autorisations(), [$this->lyon->getKey()])` ; `app(TenantContext::class)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(StreamedResponse::class, $reponse)
5. $this->assertNotContains('EDF', $fournisseurs, 'Paris n\'est pas ouvert au cabinet : sa charge n\'est jamais dans le fichier.')
6. $this->assertContains('SCI des Halles', $fournisseurs, '« Toute la société » reste ouverte au cabinet.')
7. $this->assertSame([$this->societe->getKey(), $this->collaborateur->getKey()], [$entree->societe_id, $entree->auteur_id], 'Inscrit au journal du client, au nom du collaborateur.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_sans_l_autorisation_n_ouvre_pas_la_page_et_n_a_donc_aucun_etat`

- **Ligne** : 464
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaire, $lien, $sansLesCharges, null)` ; `app(TenantContext::class)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertForbidden()
5. $this->assertFalse(EntreeAudit::query()->withoutGlobalScopes()->where('action', ActionAuditee::EtatDesChargesTelecharge->value)->exists())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_charge_d_une_autre_societe_n_apparait_jamais`

- **Ligne** : 476
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaireDe($autre), $autre->societe, $this->saisie(champs: ['fournisseur' => 'Bailleur d\'ailleurs', 'numero_piece' => 'A-1…` ; `app(EtatDesCharges::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertNotContains('Bailleur d\'ailleurs', array_map(fn (Charge $charge): ?string => $charge->fournisseur, $contenu->charges))
6. $this->assertSame(277200, $contenu->total)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
