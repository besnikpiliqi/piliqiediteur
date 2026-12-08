# `tests/Feature/Facturation/AssuranceProfessionnelleTest.php`

- **Sort du fichier** : adapter
- **Module** : 3 (5)
- **Objet** : Assurance professionnelle de la société et sa mention.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 32 ; sorts : adapter 5

## `test_sans_assurance_un_devis_se_numerote_et_une_vente_s_emet_dans_le_commerce_et_les_services`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DevisPdfGenerator::class)` ; `app(FacturePdfGenerator::class)` ; `$this->emettre($this->professionnel())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AssuranceProfessionnelleTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([null, null, null, null], array_values($magasin->societe->only(ModifierIdentiteSocieteAction::CHAMPS_DE_L_ASSURANCE)))
3. $this->assertNull(Emetteur::duMagasin($magasin->fresh())->ligneDeLAssurance())
4. $this->assertStringNotContainsString('Assurance professionnelle', $html)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_champ_d_assurance_sans_assureur_ni_garant_est_refuse`

- **Ligne** : 130
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; aides : `magasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ASSURANCE`.
- **Geste** : `app(ModifierIdentiteSocieteAction::class)` ; `->handle($this->proprietaireDe($magasin), $societe, [$champ => self::ASSURANCE[$champ]])` ; `->handle($this->proprietaireDe($magasin), $societe, ['assurance_assureur' => ' ', $champ => self::ASSURANCE[$champ]])` ; `Livewire::test(IdentiteSociete::class)` ; `->fillForm([$champ => self::ASSURANCE[$champ]])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AssuranceProfessionnelleTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($this->proprietaireDe($magasin), $societe, [$champ => self::ASSURANCE[$champ]]), fn (ValidationException $refus): bool => $refus->errors() === ['assurance_assureur' => [ModifierIdentiteSocieteAction::MESSAGE_ASSUREUR_EXIGE]],)
3. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($this->proprietaireDe($magasin), $societe, ['assurance_assureur' => ' ', $champ => self::ASSURANCE[$champ]]), fn (ValidationException $refus): bool => $refus->errors() === ['assurance_assureur' => [ModifierIdentiteSocieteAction::MESSAGE_ASSUREUR_EXIGE]],)
4. ->assertHasFormErrors(['assurance_assureur'])
5. ->assertSee(ModifierIdentiteSocieteAction::MESSAGE_ASSUREUR_EXIGE)
6. $this->assertSame([null, null, null, null], array_values($societe->fresh()->only(ModifierIdentiteSocieteAction::CHAMPS_DE_L_ASSURANCE)))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_assurance_renseignee_s_imprime_dans_le_pied_des_devis_des_factures_des_tickets_et_des_avoirs`

- **Ligne** : 161
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `magasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ASSURANCE`, `LIGNE`.
- **Geste** : `app(ModifierIdentiteSocieteAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, self::ASSURANCE)` ; `$this->emettre($client)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]])` ; `app(DevisPdfGenerator::class)` ; `app(FacturePdfGenerator::class)` ; `app(AvoirPdfGenerator::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AssuranceProfessionnelleTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(self::LIGNE, $this->pieds($html)[0], $document)
3. $this->assertMatchesRegularExpression('/<div class="identite">[^<]*<\/div>\s*<div class="pied">'.preg_quote(e(self::LIGNE), '/').'<\/div>/', $html, $document)
4. $this->assertSame([self::LIGNE, 143], [$pied->lignes[0], mb_strlen(self::LIGNE)])
5. $this->assertSame((new PiedDePage($pied->identite, array_slice($pied->lignes, 1)))->hauteurEnMillimetres() + 6, $pied->hauteurEnMillimetres())
6. $this->assertSame('Assurance professionnelle : Mutuelle du Bâtiment, couverture : France métropolitaine', Emetteur::duMagasin($magasin->fresh())->ligneDeLAssurance())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_assurance_se_fige_a_l_emission_et_son_changement_s_inscrit_au_journal_d_audit`

- **Ligne** : 194
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `magasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ASSURANCE`, `NOUVELLE_ASSURANCE`, `LIGNE`, `NOUVELLE_LIGNE`.
- **Geste** : `app(ModifierIdentiteSocieteAction::class)` ; `->handle($proprietaire, $magasin->societe, self::ASSURANCE)` ; `$this->emettre($client)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]])` ; `->handle($proprietaire, $magasin->societe, self::NOUVELLE_ASSURANCE)` ; `app(FacturePdfGenerator::class)` ; `app(AvoirPdfGenerator::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AssuranceProfessionnelleTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([self::LIGNE, self::LIGNE, self::LIGNE, self::LIGNE], [$this->pieds(app(FacturePdfGenerator::class)->html($facture->fresh()))[0], $this->pieds(app(FacturePdfGenerator::class)->html($ticket->fresh()))[0], $this->pieds(app(AvoirPdfGenerator::class)->html($avoir->fresh()))[0], $this->pieds(app(DevisPdfGenerator::class)->html($devis->fresh()))[0],])
3. $this->assertSame(self::NOUVELLE_LIGNE, $this->pieds(app(FacturePdfGenerator::class)->html($brouillon))[0])
4. $this->assertSame([[self::parCle(array_fill_keys(ModifierIdentiteSocieteAction::CHAMPS_DE_L_ASSURANCE, null)), self::parCle(self::ASSURANCE)], [self::parCle(self::ASSURANCE), self::parCle(self::NOUVELLE_ASSURANCE)],], $changements->map(fn (EntreeAudit $entree): array => [self::parCle($entree->anciennes_valeurs), self::parCle($entree->nouvelles_valeurs)])->all())
5. $this->assertSame([$proprietaire->id, $proprietaire->id], $changements->map(fn (EntreeAudit $entree): int => (int) $entree->auteur_id)->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_n_a_pas_de_bloc_d_assurance`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ASSURANCE`.
- **Geste** : `app(RepertoireSirene::class)` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($proprietaire, $cabinet, [...self::ASSURANCE, 'capital_social' => '5000', 'immatriculation' => 'RCS Paris'])`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['immatriculation' => 'RCS Paris', 'assurance_assureur' => null, 'assurance_adresse' => null, 'assurance_contrat' => null, 'assurance_couverture' => null], $cabinet->fresh()->only(['immatriculation', ...ModifierIdentiteSocieteAction::CHAMPS_DE_L_ASSURANCE]))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
