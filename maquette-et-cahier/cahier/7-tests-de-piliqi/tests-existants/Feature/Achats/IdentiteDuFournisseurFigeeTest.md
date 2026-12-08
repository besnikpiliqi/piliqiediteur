# `tests/Feature/Achats/IdentiteDuFournisseurFigeeTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (10)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 122 ; sorts : adapter 10

## `test_la_validation_fige_toute_l_identite_du_fournisseur`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIENNE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(self::ANCIENNE, self::identiteFigee($achat))
4. $this->assertSame(self::ANCIENNE, $achat->copieFournisseur()->enTableau())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_n_a_aucune_identite_figee_et_lit_la_fiche`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `CHAMPS`, `ANCIENNE`, `NOUVELLE`.
- **Geste** : `app(TenantContext::class)` ; `$this->modifierLaFiche('societe')` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::responsableDeTest($this->lyon1), FactureAchat::query()->findOrFail($brouillon->id))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(array_fill_keys(self::CHAMPS, null), self::identiteFigee($brouillon))
4. $this->assertSame(self::ANCIENNE, app(TenantContext::class)->runAs($this->lyon1, fn (): array => FactureAchat::query()->findOrFail($brouillon->id)->copieFournisseur()->enTableau()))
5. $this->assertSame(self::NOUVELLE, (array) DB::table('fournisseurs')->where('id', $this->fournisseur->id)->first(self::CHAMPS)) ⟵ IdentiteDuFournisseurFigeeTest::modifierLaFiche()
6. $this->assertSame(array_fill_keys(self::CHAMPS, null), self::identiteFigee($brouillon))
7. $this->assertSame(self::NOUVELLE, app(TenantContext::class)->runAs($this->lyon1, fn (): array => FactureAchat::query()->findOrFail($brouillon->id)->copieFournisseur()->enTableau()))
8. $this->assertSame(self::NOUVELLE, self::identiteFigee($valide))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_modification_de_la_fiche_ne_reecrit_jamais_un_achat_valide`

- **Ligne** : 277
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIENNE`, `NOUVELLE`.
- **Geste** : `$this->modifierLaFiche($chemin)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (23) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(self::NOUVELLE, (array) DB::table('fournisseurs')->where('id', $this->fournisseur->id)->first(self::CHAMPS)) ⟵ IdentiteDuFournisseurFigeeTest::modifierLaFiche()
4. $this->assertSame(self::ANCIENNE, self::identiteFigee($ancien))
5. $this->assertSame(self::NOUVELLE, self::identiteFigee($nouveau))
6. $this->assertSame(self::NOUVELLE, self::identiteFigee($deLyon2))
7. $this->assertSame(self::ANCIENNE, app(TenantContext::class)->runAs($this->lyon1, fn (): array => AvoirFournisseur::query()->findOrFail($avoir->id)->copieFournisseur()->enTableau()))
8. $this->assertStringContainsString('Grossiste Lyonnais', $pdf)
9. $this->assertStringContainsString('SIRET 73282932000074', $pdf)
10. $this->assertStringContainsString('N° de TVA FR40732829320', $pdf)
11. $this->assertStringNotContainsString('Grossiste du Rhône', $pdf)
12. $this->assertStringNotContainsString('BE0123456789', $pdf)
13. $this->assertStringContainsString('Grossiste du Rhône', $pdfDuNouveau)
14. $this->assertStringContainsString('N° de TVA BE0123456789', $pdfDuNouveau)
15. $this->assertStringNotContainsString('Grossiste Lyonnais', $pdfDuNouveau)
16. $this->assertStringNotContainsString('73282932000074', $pdfDuNouveau)
17. $this->assertStringNotContainsString('FR40732829320', $pdfDuNouveau)
18. $this->assertSame(self::parNumero([(string) $ancien->numero => 'Grossiste Lyonnais', (string) $nouveau->numero => 'Grossiste du Rhône', (string) $avoir->numero => 'Grossiste Lyonnais',]), $this->tiersTrouves($this->lyon1))
19. $this->assertSame([(string) $deLyon2->numero => 'Grossiste du Rhône'], $this->tiersTrouves($this->lyon2))
20. $this->assertSame(self::parNumero([(string) $ancien->numero => [['Grossiste Lyonnais', '73282932000074']], (string) $nouveau->numero => [['Grossiste du Rhône', 'BE0123456789']], (string) $avoir->numero => [['Grossiste Lyonnais', '73282932000074']],]), $this->tiersDuRecapitulatif($this->lyon1))
21. $this->assertSame(RecapitulatifDesDocuments::COLONNES, $lignes[0]) ⟵ IdentiteDuFournisseurFigeeTest::tiersDuRecapitulatif()
22. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
23. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_un_changement_de_fournisseur_a_la_correction_refige_l_identite`

- **Ligne** : 326
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIENNE`.
- **Geste** : `$this->modifierLaFiche('magasin')` ; `app(TenantContext::class)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::responsableDeTest($this->lyon1), $relu, Fournisseur::query()->findOrFail($fournisseur->id), [['produit_id' => $produit, 'quantite' => …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(self::NOUVELLE, (array) DB::table('fournisseurs')->where('id', $this->fournisseur->id)->first(self::CHAMPS)) ⟵ IdentiteDuFournisseurFigeeTest::modifierLaFiche()
4. $this->assertSame(self::ANCIENNE, self::identiteFigee($achat))
5. $this->assertSame(['nom' => 'Autre grossiste', 'siret' => '12121212000020', 'numero_tva' => null, 'adresse' => '5 rue Mercière', 'complement_adresse' => null, 'code_postal' => '69002', 'ville' => 'Lyon', 'pays' => 'FR'], self::identiteFigee($achat))
6. $this->assertSame($autre->id, DB::table('factures_achat')->where('id', $achat->id)->value('fournisseur_id'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_recu_par_l_api_fige_aussi_son_fournisseur`

- **Ligne** : 350
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIENNE`.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAchatAction::class)` ; `->handle($auteur, $this->fournisseur, [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ht' => '15.00']], ['source' => SourceFactureAch…` ; `app(ValiderFactureAchatAction::class)` ; `->handle($auteur, $recu)` ; `$this->modifierLaFiche('magasin')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(SourceFactureAchat::Api, $achat->source)
4. $this->assertSame(self::ANCIENNE, self::identiteFigee($achat))
5. $this->assertSame(self::NOUVELLE, (array) DB::table('fournisseurs')->where('id', $this->fournisseur->id)->first(self::CHAMPS)) ⟵ IdentiteDuFournisseurFigeeTest::modifierLaFiche()
6. $this->assertSame(self::ANCIENNE, self::identiteFigee($achat))
7. $this->assertSame([(string) $achat->numero => 'Grossiste Lyonnais'], $this->tiersTrouves($this->lyon1))
8. $this->assertStringContainsString('SIRET 73282932000074', $this->ficheDeSaisie($achat))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_d_ecrire_l_identite_figee_d_un_achat_valide`

- **Ligne** : 395
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIENNE`.
- **Geste** : `DB::table('factures_achat')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->fail('La garde de l\'identité du fournisseur accepte cette écriture.') ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
4. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
5. $this->assertStringContainsString(GardesDeLIdentiteDuFournisseur::GARDE.' : ', $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
6. $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $achat->id)->update([$colonne => $valeur]))
7. $this->assertSame(self::ANCIENNE, self::identiteFigee($achat))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_recopier_la_fiche_modifiee_sur_un_achat_valide`

- **Ligne** : 407
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVELLE`, `ANCIENNE`.
- **Geste** : `$this->modifierLaFiche('societe')` ; `DB::table('factures_achat')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(self::NOUVELLE, (array) DB::table('fournisseurs')->where('id', $this->fournisseur->id)->first(self::CHAMPS)) ⟵ IdentiteDuFournisseurFigeeTest::modifierLaFiche()
4. $this->fail('La garde de l\'identité du fournisseur accepte cette écriture.') ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
5. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
6. $this->assertStringContainsString(GardesDeLIdentiteDuFournisseur::GARDE.' : ', $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
7. $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $achat->id)->update($nouvelle))
8. $this->assertSame(self::ANCIENNE, self::identiteFigee($achat))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_identite_sur_un_brouillon_et_une_copie_qui_n_est_pas_la_fiche`

- **Ligne** : 426
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIENNE`, `CHAMPS`.
- **Geste** : `DB::table('factures_achat')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->fail('La garde de l\'identité du fournisseur accepte cette écriture.') ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
4. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
5. $this->assertStringContainsString(GardesDeLIdentiteDuFournisseur::GARDE.' : ', $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
6. $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['fournisseur_nom' => 'Grossiste Lyonnais']))
7. $this->fail('La garde de l\'identité du fournisseur accepte cette écriture.') ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
8. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
9. $this->assertStringContainsString(GardesDeLIdentiteDuFournisseur::GARDE.' : ', $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
10. $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['statut' => 'validee', ...$copie, 'fournisseur_ville' => 'Villeurbanne']))
11. $this->fail('La garde de l\'identité du fournisseur accepte cette écriture.') ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
12. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
13. $this->assertStringContainsString(GardesDeLIdentiteDuFournisseur::GARDE.' : ', $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
14. $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['statut' => 'validee']))
15. $this->assertSame(array_fill_keys(self::CHAMPS, null), self::identiteFigee($brouillon))
16. $this->assertSame('brouillon', DB::table('factures_achat')->where('id', $brouillon->id)->value('statut'))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_la_garde_la_contrainte_de_la_table_tient_encore`

- **Ligne** : 447
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIENNE`.
- **Geste** : `$this->retirerLeDeclencheur('factures_achat', GardesDeLIdentiteDuFournisseur::GARDE)` ; `DB::table('factures_achat')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->fail('La contrainte de l\'identité du fournisseur accepte cette écriture.')
4. $this->assertSame('23514', $refus->errorInfo[0] ?? null, $refus->getMessage())
5. $this->assertStringContainsString('factures_achat_identite_du_fournisseur', $refus->getMessage())
6. $this->assertSame(self::ANCIENNE, self::identiteFigee($valide))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_ne_fige_jamais_l_identite_d_une_autre_societe`

- **Ligne** : 477
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIENNE`.
- **Geste** : `DB::table('factures_achat')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (20) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(self::ANCIENNE, self::identiteFigee($deLyon))
4. $this->assertSame($deMarseille, self::identiteFigee($aMarseille))
5. $this->fail('La garde de l\'identité du fournisseur accepte cette écriture.') ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
6. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
7. $this->assertStringContainsString(GardesDeLIdentiteDuFournisseur::GARDE.' : ', $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
8. $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $brouillon->id)->update(['statut' => 'validee', ...$copieDeMarseille]))
9. $this->fail('La garde de l\'identité du fournisseur accepte cette écriture.') ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
10. $this->assertSame('P0001', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
11. $this->assertStringContainsString(GardesDeLIdentiteDuFournisseur::GARDE.' : ', $refus->getMessage()) ⟵ IdentiteDuFournisseurFigeeTest::assertRefusDeLaGarde()
12. $this->assertRefusDeLaGarde(fn () => DB::table('factures_achat')->where('id', $deLyon->id)->update($copieDeMarseille))
13. $this->assertSame([(string) $deLyon->numero => [['Grossiste Lyonnais', '73282932000074']]], $this->tiersDuRecapitulatif($this->lyon1))
14. $this->assertSame(RecapitulatifDesDocuments::COLONNES, $lignes[0]) ⟵ IdentiteDuFournisseurFigeeTest::tiersDuRecapitulatif()
15. $this->assertSame([(string) $aMarseille->numero => [['Grossiste Lyonnais', '12121212000020']]], $this->tiersDuRecapitulatif($this->marseille))
16. $this->assertSame(RecapitulatifDesDocuments::COLONNES, $lignes[0]) ⟵ IdentiteDuFournisseurFigeeTest::tiersDuRecapitulatif()
17. $this->assertStringNotContainsString('73282932000074', $this->ficheDeSaisie($aMarseille))
18. $this->assertStringNotContainsString('12121212000020', $this->ficheDeSaisie($deLyon))
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
