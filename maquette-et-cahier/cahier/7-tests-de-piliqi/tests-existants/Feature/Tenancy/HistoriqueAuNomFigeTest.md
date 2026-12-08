# `tests/Feature/Tenancy/HistoriqueAuNomFigeTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 45 ; sorts : adapter 4

## `test_les_ecrans_de_l_historique_affichent_le_nom_tel_qu_il_etait_au_moment_de_l_operation`

- **Ligne** : 141
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/FigeLeNomDeSesAuteursTest` · `test_nom_tel_qu_au_moment_du_geste`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `$this->vendre($vendeur, Client::factory()->create(['nom' => 'Client du ticket', 'email' => 'client@exemple.fr']), [])` ; `app(EnregistrerPaiementAction::class)` ; `->handle($vendeur, $ticket->client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '12.00', 'recu_le' => Calendrier::deParis()->aujou…` ; `app(NoterBordereauDetaxeAction::class)` ; `->handle($vendeur, $ticket, 'BD-2026-0001')` ; `app(EnvoyerDocumentAction::class)` ; `->handle($vendeur, $ticket, 'client@exemple.fr', null)` ; `$this->vendre($vendeur, Client::factory()->create(['nom' => 'Client de Fort-de-France']), ['nature_operation' => NatureOperation::LivraisonDom, 'livr…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (20) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors() ⟵ HistoriqueAuNomFigeTest::changerSonNomDansSonProfil()
3. $this->assertSame($nom, $compte->fresh()->name) ⟵ HistoriqueAuNomFigeTest::changerSonNomDansSonProfil()
4. ->assertHasNoFormErrors() ⟵ HistoriqueAuNomFigeTest::changerSonNomDansSonProfil()
5. $this->assertSame($nom, $compte->fresh()->name) ⟵ HistoriqueAuNomFigeTest::changerSonNomDansSonProfil()
6. ->assertTableColumnStateSet('cree_par_nom', 'Paul Martin', $ticket)
7. ->assertTableColumnStateSet('cree_par_nom', 'Paul Martin', $versLaMartinique)
8. ->assertTableColumnStateSet('cree_par_nom', 'Paul Martin', $paiement)
9. ->assertTableColumnStateSet('vendeur_nom', 'Paul Martin', $releve)
10. ->assertTableColumnStateSet('mode_fermeture', 'Fermée par Claire Martin', $releve)
11. ->assertOk()
12. ->assertSeeText('par Paul Martin')
13. ->assertSeeText('Demandé par')
14. ->assertDontSeeText('Paul Durand')
15. ->assertOk()
16. ->assertSeeText('par Paul Martin')
17. ->assertDontSeeText('Paul Durand')
18. ->assertDontSeeText('Paul Durand')
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_retire_puis_reintegre_ne_change_pas_le_nom_affiche_dans_l_historique_de_la_societe`

- **Ligne** : 185
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/FigeLeNomDeSesAuteursTest` · `test_nom_tel_qu_au_moment_du_geste`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `$this->vendre($vendeur, Client::factory()->create(), [])` ; `app(ChangerStatutCompteAction::class)` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('Paul Martin', $ticket->fresh()->cree_par_nom)
3. $this->assertSame($contenuAvant, $this->enregistrementDe($ticket)->contenu)
4. $this->assertSame(['id' => $vendeur->id, 'nom' => 'Paul Martin'], $this->enregistrementDe($ticket)->contenuSigne()['operateur'])
5. $this->assertSame($auditAvant, $this->journalDAudit($magasin))
6. ->assertTableColumnStateSet('cree_par_nom', 'Paul Martin', $ticket)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_colonne_qui_designe_une_personne_dans_l_historique_a_son_nom_fige`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/FigeLeNomDeSesAuteursTest` · `test_nom_tel_qu_au_moment_du_geste`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOMS_FIGES`, `HORS_HISTORIQUE`.
- **Geste** : `(new ReflectionMethod($modeles[$table], 'colonnesAuNomFige'))`.
- **Ce qui change** :
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertTrue($colonnes->has($colonneDuNom), "{$table}.{$colonneDuNom} manque.")
2. $this->assertSame($colonnes[$colonne]['nullable'], $colonnes[$colonneDuNom]['nullable'], "{$table}.{$colonneDuNom} n'a pas la nullabilité de {$colonne}.")
3. $this->assertArrayHasKey($table, $modeles, "Aucun modèle pour {$table}.")
4. $this->assertContains(FigeLeNomDeSesAuteurs::class, class_uses_recursive($modeles[$table]), "{$modeles[$table]} ne fige pas les noms.")
5. $this->assertSame($couples, $declarees, "{$modeles[$table]} ne déclare pas les couples attendus.")
6. $this->assertSame($listees, $versUnCompte)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_fige_ne_se_modifie_jamais_apres_coup`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/FigeLeNomDeSesAuteursTest` · `test_nom_tel_qu_au_moment_du_geste`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->create(), $this->lignes())` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, $brouillon->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $brouillon->forceFill(['cree_par_nom' => 'Quelqu\'un d\'autre'])->save(), LogicException::class, 'Le nom figé d\'une personne dans l\'historique ne se modifie jamais.')
3. $this->assertThrows(fn () => $brouillon->fresh()->forceFill(['notes' => 'Note', 'cree_par_nom' => 'Paul Durand'])->save(), LogicException::class, 'Le nom figé d\'une personne dans l\'historique ne se modifie jamais.')
4. $this->assertSame('Paul Martin', $brouillon->fresh()->cree_par_nom)
5. $this->assertSame('Alice Martin', $brouillon->fresh()->cree_par_nom)
6. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle($responsable, $brouillon->fresh())->forceFill(['cree_par_nom' => 'Paul Durand'])->save(), LogicException::class)
7. $this->assertSame('Alice Martin', Facture::query()->sole()->cree_par_nom)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
