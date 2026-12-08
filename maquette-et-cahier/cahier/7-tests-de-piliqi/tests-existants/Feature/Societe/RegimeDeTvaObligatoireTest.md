# `tests/Feature/Societe/RegimeDeTvaObligatoireTest.php`

- **Sort du fichier** : adapter
- **Module** : 3 (6)
- **Objet** : Identité et paramètres fiscaux de la société, régime de TVA.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 60 ; sorts : adapter 6

## `test_sans_regime_chaque_operation_commerciale_reelle_est_refusee`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, $cable)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => 12, 'recu_le' => '2026-11-05'], [['facture_id' => $f…` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]], ['date_validi…` ; `app(CreerDevisAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::vendreAuComptant(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]]), VenteNonAutoriseeException::class, Magasin::REFUS_REGIME_A_DEMANDER)
3. $this->assertThrows(fn () => $this->emettre($client, $cable), VenteNonAutoriseeException::class, Magasin::REFUS_REGIME_A_DEMANDER)
4. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour'), VenteNonAutoriseeException::class, Magasin::REFUS_REGIME_A_DEMANDER)
5. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => 12, 'recu_le' => '2026-11-05'], [['facture_id' => $facture->id, 'montant' => 12]]), VenteNonAutoriseeException::class, Magasin::REFUS_REGIME_A_DEMANDER)
6. $this->assertThrows(fn () => app(EmettreDevisAction::class)->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]], ['date_validite' => '2026-12-05'])), VenteNonAutoriseeException::class, Magasin::REFUS_REGIME_A_DEMANDER)
7. $this->assertSame($enregistrements, EnregistrementFiscal::query()->whereIn('chaine', [ChaineFiscale::Vente->value, ChaineFiscale::Encaissement->value])->count())
8. $this->assertSame([1, 0, 0], [Facture::query()->whereNotNull('numero')->count(), Avoir::query()->count(), Paiement::query()->count()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_dit_de_choisir_le_regime_a_qui_le_regle_et_de_le_demander_aux_autres`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierParametresFiscauxSocieteAction::class)` ; `->handle($proprietaire, $magasin->societe->fresh(), ['regime_tva' => RegimeTva::ReelNormalTrimestriel->value])` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('Choisissez d\'abord le régime de TVA de la société dans ses paramètres fiscaux.', Magasin::REFUS_REGIME_A_CHOISIR)
3. $this->assertSame('Le régime de TVA de la société n\'est pas encore choisi : demandez-le au propriétaire.', Magasin::REFUS_REGIME_A_DEMANDER)
4. $this->assertSame(Magasin::REFUS_REGIME_A_CHOISIR, $magasin->refusDeVente($proprietaire))
5. $this->assertSame(Magasin::REFUS_REGIME_A_CHOISIR, $magasin->refusDeVente($fiscal))
6. $this->assertSame(Magasin::REFUS_REGIME_A_DEMANDER, $magasin->refusDeVente($sansLaFiscalite))
7. $this->assertSame(Magasin::REFUS_REGIME_A_DEMANDER, $magasin->refusDeVente($vendeur))
8. $this->assertSame(Magasin::REFUS_REGIME_A_DEMANDER, $magasin->refusDeVente())
9. $this->assertFalse($magasin->peutVendre())
10. $this->assertNotNull($ticket->numero)
11. $this->assertTrue($magasin->fresh()->peutVendre())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_vente_un_encaissement_ou_un_devis_numerote_sans_regime`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]], ['date_validite' => '2026-12-05'])` ; `DB::table('enregistrements_fiscaux')` ; `DB::table('devis')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('enregistrements_fiscaux')->insert($copie($refusee))), QueryException::class, GardesDuRegimeDeTva::MESSAGE)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('devis')->where('id', $devis->id)->update(['numero' => 'DEV-LYON-2026-000001'])), QueryException::class, GardesDuRegimeDeTva::MESSAGE)
4. $this->assertSame(1, DB::table('enregistrements_fiscaux')->where('sequence', '>=', 1000)->count())
5. $this->assertNull($devis->fresh()->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_a_faire_de_la_societe_et_du_magasin_demandent_le_regime`

- **Ligne** : 160
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('societes')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Choisissez le régime de TVA de la société.', UrgenceAFaire::Rouge, false, ParametresFiscauxSociete::getUrl(panel: 'societe', tenant: $magasin->societe), 'Choisir le régime'], [$pourLeProprietaire?->phrase, $pourLeProprietaire?->urgence, $pourLeProprietaire?->aSurveiller, $pourLeProprietaire?->url, $pourLeProprietaire?->bouton])
3. $this->assertSame([Magasin::REFUS_REGIME_A_DEMANDER, true, null], [$pourLAdministrateur?->phrase, $pourLAdministrateur?->aSurveiller, $pourLAdministrateur?->url])
4. $this->assertSame([Magasin::REFUS_REGIME_A_DEMANDER, UrgenceAFaire::Rouge, true], [$duMagasin?->phrase, $duMagasin?->urgence, $duMagasin?->aSurveiller])
5. $this->assertSame(Magasin::REFUS_REGIME_A_CHOISIR, $this->choseDuMagasin($proprietaire, $magasin)?->phrase)
6. $this->assertNull($this->choseDeLaSociete($proprietaire, $magasin))
7. $this->assertNull($this->choseDuMagasin($vendeur, $magasin))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_en_lecture_seule_ne_demande_ni_le_regime_ni_le_credit`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TableauDeBord::class)` ; `app(ChosesAFaireDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::revoquerLaSociete() → TestCase::codeDuCourrier()
3. $this->assertTrue($societe->estEnLectureSeule())
4. $this->assertNull($this->choseDeLaSociete($proprietaire, $magasin))
5. $this->assertNull($this->choseDuMagasin($proprietaire, $magasin))
6. $this->assertSame($magasin->fresh()->refusEnLectureSeule(), $magasin->fresh()->refusDeVente($proprietaire))
7. ->assertDontSeeHtml('data-message-de-la-tva')
8. $this->assertSame([false, 'Pas encore choisi : il ne se choisit pas tant que votre société est en lecture seule.', null], [$regime['faite'], $regime['etat'], $regime['url']])
9. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
10. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::revoquerLaSociete() → TestCase::codeDuCourrier()
11. ->assertDontSeeHtml('data-message-de-la-tva')
12. $this->assertNotContains(TextesDuCreditDeTva::TITRE_DE_L_ETAPE, array_column($etapes, 'titre'))
13. $this->assertSame([], array_values(array_filter(app(ChosesAFaireDeLaSociete::class)->delaSociete($proprietaireAuReel, $revoquee), fn (ChoseAFaire $chose): bool => str_starts_with($chose->cle, 'credit_de_tva'))))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_d_etapes_demande_le_regime_avant_le_premier_magasin`

- **Ligne** : 226
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `Livewire::test(TableauDeBord::class)` ; `DB::table('societes')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertLessThan(array_search(TableauDeBord::ETAPE_PREMIER_MAGASIN, $titres, true), array_search(TableauDeBord::ETAPE_REGIME_DE_TVA, $titres, true))
3. $this->assertSame([false, 'Obligatoire avant la première vente : il dit comment PILIQI calcule votre TVA et à quel rythme vous la déclarez.'], [$regime['faite'], $regime['etat']])
4. $this->assertSame([true, 'Régime choisi : Réel normal, déclaration trimestrielle (CA3).'], [$regime['faite'], $regime['etat']])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
