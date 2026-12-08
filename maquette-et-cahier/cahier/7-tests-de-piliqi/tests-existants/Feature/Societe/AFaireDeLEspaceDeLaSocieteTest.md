# `tests/Feature/Societe/AFaireDeLEspaceDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (5)
- **Objet** : Espace de la société : « À faire », caisses et factures à encaisser.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 69 ; sorts : adapter 5

## `test_la_nomination_d_un_responsable_par_un_administrateur_reste_jusqu_a_ce_que_le_proprietaire_la_garde`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($julie, $paul, RoleMagasin::Responsable)` ; `Livewire::test(FicheDuMembre::class, ['record' => $paul->getRouteKey()])` ; `app(GarderUneNominationAction::class)` ; `->handle($julie, Affectation::query()->where('user_id', $paul->id)->sole())` ; `->callAction('garderLaNomination')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Paul a été nommé responsable de Lyon par Julie : gardez ou annulez cette nomination.', UrgenceAFaire::Orange, MembreResource::getUrl('view', ['record' => $paul->id])], [$chose?->phrase, $chose?->urgence, $chose?->url])
3. $this->assertNull($this->chose($julie, $magasin->societe, 'nomination'))
4. ->assertActionHidden('garderLaNomination')
5. $this->assertThrows(fn () => app(GarderUneNominationAction::class)->handle($julie, Affectation::query()->where('user_id', $paul->id)->sole()), AuthorizationException::class, PorteeDesDroits::REFUS)
6. ->assertActionVisible('annulerLaNomination')
7. ->assertHasNoActionErrors()
8. ->assertActionHidden('garderLaNomination')
9. ->assertActionHidden('annulerLaNomination')
10. $this->assertSame([RoleMagasin::Responsable, null, null], [$affectation->role, $affectation->nomme_par, $affectation->avant_la_nomination])
11. $this->assertTrue($paul->fresh()->estResponsableDe($magasin))
12. $this->assertNull($this->chose($proprietaire, $magasin->societe, 'nomination'))
13. $this->assertCount(1, $entrees)
14. $this->assertSame(['id' => $paul->id, 'nom' => 'Paul'], $entrees[0]->nouvelles_valeurs['compte'] ?? null)
15. $this->assertSame(['id' => $julie->id, 'nom' => 'Julie'], $entrees[0]->nouvelles_valeurs['nomme_par'] ?? null)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecart_au_repertoire_sirene_reste_jusqu_a_c_est_verifie_par_qui_gere_ce_magasin`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->artisan('app:reverifier-sirene', ['--toutes' => true])` ; `app(TenantContext::class)` ; `app(VerifierUnEcartSireneAction::class)` ; `->handle($sansMagasins, $ecart)` ; `Livewire::test(TableauDeBord::class)` ; `->callAction('verifierLEcart', arguments: ['ecart' => $ecart->id])` ; `->handle($proprietaire, $ecart)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A7 : le cabinet a ses propres établissements (`CLAUDE.md`, « Produit »).
- **Assertions** (20) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSuccessful()
4. $this->assertSame([(int) $magasin->id, false], [(int) $ecart->magasin_id, $ecart->negatif])
5. $this->assertStringContainsString("Ma Boutique (SIRET {$magasin->siret}) : L'adresse du magasin n'est plus celle que le répertoire donne de son établissement", $ecart->motif)
6. $this->assertSame([(int) $ecart->id, 'C\'est vérifié'], [$pourLeProprietaire?->cible, $pourLeProprietaire?->bouton])
7. $this->assertNotNull($this->chose($gerant, $societe, 'ecart_sirene'))
8. $this->assertNull($this->chose($sansMagasins, $societe, 'ecart_sirene'))
9. $this->assertThrows(fn () => app(VerifierUnEcartSireneAction::class)->handle($sansMagasins, $ecart), AuthorizationException::class, PorteeDesDroits::REFUS)
10. ->assertSee($ecart->motif)
11. ->assertHasNoActionErrors()
12. ->assertDontSee($ecart->motif)
13. $this->assertSame((int) $gerant->id, (int) $ecart->fresh()->verifie_par)
14. $this->assertSame('Gérant', $ecart->fresh()->verifie_par_nom)
15. $this->assertNull($this->chose($proprietaire, $societe, 'ecart_sirene'))
16. $this->assertCount(1, $entrees)
17. $this->assertSame($ecart->motif, $entrees[0]->nouvelles_valeurs['motif'] ?? null)
18. $this->assertThrows(fn () => app(VerifierUnEcartSireneAction::class)->handle($proprietaire, $ecart), LogicException::class, VerifierUnEcartSireneAction::DEJA_VERIFIE)
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ecart_dit_verifie_ne_revient_pas_a_la_reverification_suivante_qui_relit_le_meme`

- **Ligne** : 144
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->artisan('app:reverifier-sirene', ['--toutes' => true])` ; `app(TenantContext::class)` ; `app(VerifierUnEcartSireneAction::class)` ; `->handle($proprietaire, $ecart)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSuccessful()
4. $this->assertSame(1, app(TenantContext::class)->runAsSociete($societe, fn (): int => EcartSirene::query()->count()))
5. $this->assertNull($this->chose($proprietaire, $societe, 'ecart_sirene'))
6. ->assertSuccessful()
7. $this->assertNotSame($ecart->motif, $nouveau->motif)
8. $this->assertSame((int) $nouveau->id, $this->chose($proprietaire, $societe, 'ecart_sirene')?->cible)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_du_courrier_et_les_mots_de_passe_identifiants_ne_sont_que_pour_le_proprietaire`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'Vendeur'], RoleMagasin::Vendeur)` ; `->handle($proprietaire, $magasin, ['name' => 'Observateur'], RoleMagasin::Observateur)` ; `Livewire::test(ListMembres::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([UrgenceAFaire::Rouge, 'Saisir le code'], [$code?->urgence, $code?->bouton])
3. $this->assertStringContainsString('avant le 04/11/2026', (string) $code?->phrase)
4. $this->assertSame([2, MembreResource::urlDesMotsDePasseIdentifiants(), true], [$motsDePasse?->nombre, $motsDePasse?->url, $motsDePasse?->aSurveiller])
5. ->assertCountTableRecords(2)
6. ->assertCanSeeTableRecords([$vendeur])
7. $this->assertNull($this->chose($administrateur, $societe, 'code_du_courrier'))
8. $this->assertNull($this->chose($administrateur, $societe, 'mots_de_passe_identifiants'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_rien_d_une_autre_societe_et_rien_pour_un_cabinet`

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateurAilleurs, $this->membre($ailleurs, RoleMagasin::Vendeur), RoleMagasin::Responsable)` ; `app(RepertoireSirene::class)` ; `$this->artisan('app:reverifier-sirene', ['--toutes' => true])` ; `app(ChosesAFaireDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertSame(['credit_de_tva_a_venir'], $this->cles($proprietaireIci, $ici->societe))
7. $this->assertSame([], app(ChosesAFaireDeLaSociete::class)->delaSociete($proprietaireIci, $ailleurs->societe))
8. $this->assertSame([], app(ChosesAFaireDeLaSociete::class)->delaSociete($collaborateur, $ailleurs->societe))
9. $this->assertContains('nomination', $this->cles($this->proprietaireDe($ailleurs), $ailleurs->societe))
10. $this->assertContains('ecart_sirene', $this->cles($this->proprietaireDe($ailleurs), $ailleurs->societe))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
