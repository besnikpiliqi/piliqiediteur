# `tests/Feature/Filament/ActionsForgeesTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (2)
- **Objet** : Écrans du socle : établissement, équipe, notifications, panneaux.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 37 ; sorts : adapter 2

## `test_une_cle_d_un_autre_magasin_ou_d_un_collegue_dans_une_action_de_table_ou_de_masse_ne_monte_rien`

- **Ligne** : 81
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/GestesProposesTest` · `test_chaque_geste_refuse_est_cache`
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($lyon)` ; `app(CreerFactureAction::class)` ; `->handle($collegue, Client::factory()->create(), $this->lignes())` ; `app(EmettreFactureAction::class)` ; `->handle($collegue, app(CreerFactureAction::class)->handle($collegue, Client::factory()->create(), $this->lignes()))` ; `->handle($vendeur, Client::factory()->create(), $this->lignes())` ; `app(CreerDevisAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Brouillon, StatutFacture::Brouillon], [$brouillonDuCollegue->fresh()->statut, Facture::withoutGlobalScope(MagasinScope::class)->findOrFail($brouillonDeVilleurbanne->id)->statut])
3. $this->assertSame(0, EnvoiDocument::withoutGlobalScope(MagasinScope::class)->count())
4. $this->assertNotNull(Devis::withoutGlobalScope(MagasinScope::class)->find($devisDeVilleurbanne->id))
5. $this->assertTrue($vendeurDeVilleurbanne->fresh()->estActif())
6. $this->assertSame(1, Affectation::query()->where('user_id', $vendeurDeVilleurbanne->id)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_action_d_en_tete_masquee_appelee_directement_ne_fait_rien`

- **Ligne** : 151
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/GestesProposesTest` · `test_chaque_geste_propose_est_accepte`
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `administrateur()`, `proprietaireDe()`, `responsable()`, `collaborateurDuCabinetLie()`, `collaborateur()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->create(), $this->lignes())` ; `Livewire::test(ListFactures::class)` ; `app(EmettreFactureAction::class)` ; `->handle($vendeur, app(CreerFactureAction::class)->handle($vendeur, Client::factory()->create(), $this->lignes()))` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `$this->vendreParLeResponsable($magasin)` ; `Livewire::test(ListClotureCaisses::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (29) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('emettre', $brouillon)
3. ->assertActionHidden('envoyer_par_email')
4. ->assertActionHidden('cloturer')
5. ->assertActionHidden('demanderUnNouveauCourrier')
6. ->assertActionHidden('transmettreLaPropriete')
7. ->assertForbidden()
8. ->assertForbidden()
9. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
10. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
11. ->assertForbidden()
12. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
13. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
14. $this->assertThrows(fn () => Livewire::test(FicheDuCollaborateur::class, ['record' => $collegue->getRouteKey()]), ModelNotFoundException::class)
15. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
16. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
17. ->assertActionHidden('mettreFin')
18. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
19. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
20. ->assertForbidden()
21. ->assertActionHidden('ceder')
22. ->assertActionHidden('rouvrir')
23. ->assertActionHidden('declarer')
24. ->assertActionHidden('ajouterUnePersonne')
25. ->assertActionHidden('corrigerLAdresse')
26. ->assertActionHidden('redonnerLAcces')
27. $this->assertTrue($rienNAEteFait())
28. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
29. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
