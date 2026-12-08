# `tests/Feature/Calendrier/HeuresDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Calendrier de chaque établissement et contenu signé.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 37 ; sorts : adapter 4

## `test_les_caisses_de_la_societe_montrent_chaque_magasin_a_son_jour_et_a_son_heure`

- **Ligne** : 57
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `magasin()`, `ouvrirUnAutreMagasinSitue()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-07-14 12:00:00'))` ; `$this->travelTo(self::aParis('2026-07-14 14:00:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Guadeloupe, '2026-07-14 19:00'))` ; `$this->travelTo(self::aParis('2026-07-15 01:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDans($paris, $julie)` ; `$this->fermerLaCaisse($paris, $julie)` ; `$this->vendreDans($guadeloupe, $paul)` ; `$this->fermerLaCaisse($guadeloupe, $paul)` ; `Livewire::test(LesCaisses::class)` ; `->set('jour', '2026-07-14')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeuresDeLaSocieteTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeuresDeLaSocieteTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertNotContains(false, $positions, implode(' | ', $textes)) ⟵ HeuresDeLaSocieteTest::assertVoitDansLOrdre()
5. $this->assertSame($positions, collect($positions)->sort()->values()->all()) ⟵ HeuresDeLaSocieteTest::assertVoitDansLOrdre()
6. $this->assertVoitDansLOrdre($page, ['Boutique de Paris (PAR1) — journée du 15/07/2026', '14/07/2026 14:00 → 15/07/2026 03:30', 'Boutique de Pointe-à-Pitre (PTP1) — journée du 14/07/2026', '14/07/2026 00:00 (heure de la Guadeloupe) → 14/07/2026 21:00 (heure de la Guadeloupe)',])
7. $page->assertDontSee(['→ 14/07/2026 14:00', '(heure de Paris)'])
8. $this->assertNotContains(false, $positions, implode(' | ', $textes)) ⟵ HeuresDeLaSocieteTest::assertVoitDansLOrdre()
9. $this->assertSame($positions, collect($positions)->sort()->values()->all()) ⟵ HeuresDeLaSocieteTest::assertVoitDansLOrdre()
10. $this->assertVoitDansLOrdre($page, ['Boutique de Paris (PAR1) — journée du 14/07/2026', '14/07/2026 00:00 → 14/07/2026 14:00', 'Boutique de Pointe-à-Pitre (PTP1) — journée du 14/07/2026', '14/07/2026 00:00 (heure de la Guadeloupe) → 14/07/2026 21:00 (heure de la Guadeloupe)',])
11. $page->assertDontSee('→ 15/07/2026 03:30')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_factures_a_encaisser_de_la_societe_comptent_le_retard_au_jour_de_chaque_magasin`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `magasin()`, `ouvrirUnAutreMagasinSitue()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-06-14 10:00:00'))` ; `$this->travelTo(self::enUtc('2026-07-15 02:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->emettreUneFacture()` ; `app(FacturesAEncaisserDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeuresDeLaSocieteTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeuresDeLaSocieteTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertSame(['2026-07-14', '2026-07-14'], $echeances)
5. $this->assertSame([[1, 1], [1, 0]], [[$totaux[$paris->id]['nombre'], $totaux[$paris->id]['nombre_en_retard']], [$totaux[$guadeloupe->id]['nombre'], $totaux[$guadeloupe->id]['nombre_en_retard']],])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_heures_de_la_societe_restent_a_l_heure_de_paris_et_celles_d_un_magasin_d_outre_mer_sont_nommees`

- **Ligne** : 130
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `magasin()`, `administrateur()`, `membre()`, `proprietaireDe()`, `inscrireUneSociete()` ; horloge : `$this->travelTo(self::enUtc('2026-07-14 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(SuiviDesConnexions::class)` ; `Livewire::test(TableauDeBord::class)` ; `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeuresDeLaSocieteTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeuresDeLaSocieteTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. ->assertSee('Votre société est validée depuis le 15/07/2026.')
4. ->assertSee('15/07/2026 à 01:30')
5. ->assertDontSee('heure de')
6. ->assertSee('14/07/2026 à 19:30 (heure de la Guadeloupe)')
7. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire)
8. $this->assertStringContainsString('valable jusqu\'au 14/08/2026 à 01:30 (heure de Paris)', $this->texteDuDernierCourrier())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_verificateur_nomme_l_heure_d_un_magasin_d_outre_mer_dans_son_rapport`

- **Ligne** : 161
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : aides : `magasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Guadeloupe, '2027-01-02 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDans($magasin, self::responsableDeTest($magasin))` ; `DB::table('factures')` ; `$this->retirerLeDeclencheur('factures', GardesDesDocumentsEmis::nom('factures'))` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeuresDeLaSocieteTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeuresDeLaSocieteTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame('TK-PTP1-2027-000001', $ticket->numero)
4. $this->assertThrows($this->dansUnPointDeSauvegarde($reculer), QueryException::class, GardesDesDocumentsEmis::refusDeModification('factures'))
5. $this->assertContains('Le ticket TK-PTP1-2027-000001 est numéroté dans l\'année 2027 mais émis le 31/12/2026 à 21:30:00 (heure de la Guadeloupe).', $messages)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
