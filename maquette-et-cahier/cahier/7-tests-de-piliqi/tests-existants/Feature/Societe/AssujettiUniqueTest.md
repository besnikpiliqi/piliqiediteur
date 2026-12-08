# `tests/Feature/Societe/AssujettiUniqueTest.php`

- **Sort du fichier** : adapter
- **Module** : 3 (5)
- **Objet** : Identité et paramètres fiscaux de la société, régime de TVA.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 38 ; sorts : adapter 4, garder 1

## `test_la_case_s_inscrit_au_journal_d_audit_et_au_journal_des_evenements_de_chaque_magasin`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirLAdministration()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ParametresFiscauxSociete::class)` ; `->fillForm(['membre_assujetti_unique' => true])` ; `->call('save')` ; `->fillForm(['membre_assujetti_unique' => false])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('La société est membre d\'un assujetti unique (groupe TVA, art. 256 C du CGI)')
3. ->assertHasNoFormErrors()
4. ->assertFormSet(['membre_assujetti_unique' => true])
5. ->assertHasNoFormErrors()
6. $this->assertFalse($lyon->societe->fresh()->membre_assujetti_unique)
7. $this->assertSame([['parametre' => 'membre_assujetti_unique', 'ancienne_valeur' => false, 'nouvelle_valeur' => true], ['parametre' => 'membre_assujetti_unique', 'ancienne_valeur' => true, 'nouvelle_valeur' => false],], $this->parametresJournalises($magasin))
8. $this->assertSame([[['membre_assujetti_unique' => false], ['membre_assujetti_unique' => true]], [['membre_assujetti_unique' => true], ['membre_assujetti_unique' => false]]], array_map(fn ($entree): array => [$entree->anciennes_valeurs, $entree->nouvelles_valeurs], $this->entreesDAudit($lyon->societe, ActionAuditee::ParametresFiscauxModifies)),)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_case_cochee_chaque_operation_commerciale_reelle_est_refusee`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS`.
- **Geste** : `$this->emettre($client, $cable)` ; `$this->cocher($magasin, true)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => 12, 'recu_le' => '2026-11-05'], [['facture_id' => $f…` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]], ['date_validi…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => self::vendreAuComptant(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]]), VenteNonAutoriseeException::class, self::REFUS)
3. $this->assertThrows(fn () => $this->emettre($client, $cable), VenteNonAutoriseeException::class, self::REFUS)
4. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour'), VenteNonAutoriseeException::class, self::REFUS)
5. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => 12, 'recu_le' => '2026-11-05'], [['facture_id' => $facture->id, 'montant' => 12]]), VenteNonAutoriseeException::class, self::REFUS)
6. $this->assertThrows(fn () => app(EmettreDevisAction::class)->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]], ['date_validite' => '2026-12-05'])), VenteNonAutoriseeException::class, self::REFUS)
7. $this->assertSame($enregistrements, EnregistrementFiscal::query()->whereIn('chaine', [ChaineFiscale::Vente->value, ChaineFiscale::Encaissement->value])->count())
8. $this->assertSame([1, 0, 0], [Facture::query()->whereNotNull('numero')->count(), Avoir::query()->count(), Paiement::query()->count()])
9. $this->assertSame(self::REFUS, $magasin->fresh()->refusDeVente())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_case_decochee_la_vente_se_fait`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->cocher($magasin, true)` ; `$this->cocher($magasin, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($ticket->numero)
3. $this->assertTrue($magasin->fresh()->peutVendre())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_a_faire_du_magasin_dit_pourquoi_rien_ne_se_vend`

- **Ligne** : 144
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS`.
- **Geste** : `$this->cocher($magasin, true)` ; `$this->cocher($magasin, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([self::REFUS, UrgenceAFaire::Rouge, false, ParametresFiscauxSociete::getUrl(panel: 'societe', tenant: $magasin->societe)], [$pourLeProprietaire?->phrase, $pourLeProprietaire?->urgence, $pourLeProprietaire?->aSurveiller, $pourLeProprietaire?->url])
3. $this->assertSame([self::REFUS, true, null], [$pourLeVendeur?->phrase, $pourLeVendeur?->aSurveiller, $pourLeVendeur?->url])
4. $this->assertNull($this->chose($vendeur, $magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_d_inscription_le_dit_sans_champ`

- **Ligne** : 164
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(route('filament.app.auth.register'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $page->assertOk()
2. ->assertSee(InscriptionSociete::INFORMATION_ASSUJETTI_UNIQUE)
3. ->assertDontSee('membre_assujetti_unique')
4. $this->assertSame('Une société membre d\'un assujetti unique (groupe TVA, art. 256 C du CGI) ne peut pas encore vendre dans PILIQI : elle peut s\'inscrire, mais aucune vente, facture, avoir, encaissement ni devis numéroté réel n\'y sera possible.', InscriptionSociete::INFORMATION_ASSUJETTI_UNIQUE)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
