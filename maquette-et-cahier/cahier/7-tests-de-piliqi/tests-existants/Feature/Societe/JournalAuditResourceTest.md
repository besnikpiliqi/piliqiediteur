# `tests/Feature/Societe/JournalAuditResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (13)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 109 ; sorts : adapter 13

## `test_seul_le_proprietaire_consulte_le_journal_et_les_traces`

- **Ligne** : 54
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Audit/JournalDAuditTest` · `test_ouvert_au_seul_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `inscrireParUneRequete()`, `administrateur()`, `responsable()`, `collaborateurDuCabinetLie()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; `$this->actingAs($compte)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertSee('Identité de la société modifiée')
6. ->assertOk()
7. ->assertSee('203.0.113.7')
8. ->assertSee('Navigateur de test')
9. ->assertForbidden()
10. ->assertForbidden()
11. $this->assertFalse(Gate::forUser($administrateur)->allows('viewAny', EntreeAudit::class))
12. $this->assertFalse(Gate::forUser($administrateur)->allows('view', $entree))
13. $this->assertTrue(Gate::forUser($proprietaire)->allows('viewAny', EntreeAudit::class))
14. $this->assertTrue(Gate::forUser($proprietaire)->allows('view', $entree))
15. $this->assertFalse(Gate::forUser($proprietaire)->allows('update', $entree))
16. $this->assertFalse(Gate::forUser($proprietaire)->allows('delete', $entree))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_journal_d_une_autre_societe_ne_se_lit_jamais`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_echanges_des_interfaces_exterieures_dans_un_journal_a_part`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($ailleurs))` ; `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. ->assertNotFound()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_filtres_ne_proposent_que_la_societe`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Audit/JournalDAuditTest` · `test_ouvert_au_seul_proprietaire`
- **Entrée à créer** : `tests/Feature/Societe/JournalAuditResourceTest` · `test_les_filtres_ne_proposent_que_la_societe` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `inscrire()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEntreesAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame(['societe' => 'La société (hors magasin)', $lyon->id => 'Lyon Centre (LYON)', $villeurbanne->id => 'Villeurbanne (VILL)'], $page->instance()->getTable()->getFilter('portee')->getOptions(),)
4. $page->assertCanSeeTableRecords([$deLyon, $deLaSociete])
5. ->assertCanNotSeeTableRecords([$dAilleurs])
6. ->assertCountTableRecords(0)
7. ->assertCanSeeTableRecords([$deLyon])
8. ->assertCanNotSeeTableRecords([$deLaSociete])
9. ->assertCanSeeTableRecords([$deLaSociete])
10. ->assertCanNotSeeTableRecords([$deLyon])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_des_actions_retient_les_achats_et_la_transmission_de_la_propriete`

- **Ligne** : 141
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Audit/JournalDAuditTest` · `test_ouvert_au_seul_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEntreesAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($action->getLabel(), $options[$action->value])
3. ->assertCanSeeTableRecords([$transmission])
4. ->assertCanNotSeeTableRecords([$avoir])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_auteur_s_affiche_par_son_nom_au_moment_de_l_operation`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Audit/JournalDAuditTest` · `test_dans_le_style_de_la_maquette_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `inscrire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::transaction(fn (): EntreeAudit => app(JournalAudit::class)->inscrire(ActionAuditee::IdentiteModifiee, $proprietaire, null, null, ['raison_sociale…` ; `app(JournalAudit::class)` ; `Livewire::test(ListEntreesAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableColumnStateSet('auteur', 'Jeanne Martin', $parLuiMeme)
3. ->assertTableColumnStateSet('auteur', 'Le système', $parLeSysteme)
4. ->assertDontSee('Jeanne Durand')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_heure_repetee_dit_l_heure_d_ete_ou_l_heure_d_hiver`

- **Ligne** : 186
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Audit/JournalDAuditTest` · `test_deplier_une_entree_sans_appel_et_heure_repetee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:30:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEntreesAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableColumnFormattedStateSet('created_at', '25/10/2026 02:30:00 (heure d\'été)', $avant)
3. ->assertTableColumnFormattedStateSet('created_at', '25/10/2026 02:30:00 (heure d\'hiver)', $apres)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_d_un_cabinet_consulte_le_journal_de_son_cabinet_et_pas_un_collaborateur`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_journal_du_cabinet_et_evenements_de_liaison`
- **Données de départ** : aides : `ouvrirUnCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDuCabinet($cabinet))` ; `$this->actingAs($collaborateur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertOk()
4. ->assertSee('Collaborateur du cabinet créé')
5. ->assertForbidden()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_procedure_de_l_editeur_ne_montre_ni_sa_justification_ni_ses_operateurs`

- **Ligne** : 221
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_chaque_geste_du_module_1_inscrit_avant_et_apres`
- **Entrée à créer** : `tests/Feature/Societe/JournalAuditResourceTest` · `test_la_fiche_d_une_procedure_de_l_editeur_ne_montre_ni_sa_justification_ni_ses_operateurs` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `app(TenantContext::class)` ; `DB::transaction(fn (): EntreeAudit => app(JournalAudit::class)->inscrire(ActionAuditee::IdentiteModifiee, null, null, null, ['raison_sociale' => 'Mar…` ; `app(JournalAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('Une procédure exceptionnelle de l\'éditeur, qui en garde la justification et les pièces')
4. ->assertDontSee('Jean Valjean')
5. ->assertDontSee('DOSSIER-2026-0077')
6. ->assertDontSee('Opérateurs')
7. ->assertDontSee('Utilisateur du système')
8. ->assertDontSee('Machine')
9. $this->assertSame([$justification, ['alice', 'bruno']], [$entree->justification, $entree->operateur['operateurs']])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_journal_du_cabinet_ne_nomme_pas_la_personne_d_une_societe_qui_refuse_sa_demande`

- **Ligne** : 246
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_journal_du_cabinet_et_evenements_de_liaison`
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDuCabinet($cabinet))`.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'jeanne@discrete.test')` ; `app(TenantContext::class)` ; `app(RefuserLaDemandeDeLienAction::class)` ; `->handle($proprietaire->fresh(), $demande)` ; `$this->get(JournalAuditDuCabinetResource::getUrl('view', ['record' => $refus], panel: 'cabinet', tenant: $cabinet))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame(['autre_societe', null, null, ['siren' => (string) $magasin->societe->siren]], [$refus->origine, $refus->auteur_id, $refus->auteur_libelle, $refus->nouvelles_valeurs['client']])
5. ->assertOk()
6. ->assertSee('L&#039;autre société', false)
7. ->assertDontSee('Jeanne Discrète-Dupont')
8. ->assertOk()
9. ->assertDontSee('Jeanne Discrète-Dupont')
10. $this->assertSame('Jeanne Discrète-Dupont', $auJournalDuClient->auteur_libelle)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fin_de_conservation_d_une_entree_de_la_verification_suit_le_reglage_puis_la_date_de_la_societe`

- **Ligne** : 277
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_conservation_par_categorie`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `DB::table('societes')` ; `$this->get($fiche)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('6 ans après la fin de la relation avec la société')
3. ->assertSee('02/11/2032')
4. ->assertDontSee('après la fin de la relation')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_de_la_societe_n_ouvre_jamais_le_journal_d_audit`

- **Ligne** : 327
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_journal_du_cabinet_et_evenements_de_liaison`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireParUneRequete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($expert)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertForbidden()
4. $this->assertFalse(Gate::forUser($expert)->allows('viewAny', EntreeAudit::class))
5. $this->assertFalse(Gate::forUser($expert)->allows('view', $entree))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_entrees_de_l_expert_comptable_de_la_societe_nomment_leur_objet`

- **Ligne** : 348
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_chaque_geste_du_module_1_inscrit_avant_et_apres`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotEmpty($entrees)
3. ->assertOk()
4. $this->assertStringNotContainsString('Fiche (identifiant', $page)
5. $this->assertStringContainsString("(identifiant {$entree->cible_id})", $page)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_entrees_du_credit_de_tva_et_des_charges_nomment_leur_objet`

- **Ligne** : 370
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Audit/JournalDAuditTest` · `test_dans_le_style_de_la_maquette_unique`
- **Entrée à créer** : `tests/Feature/Societe/JournalAuditResourceTest` · `test_les_entrees_du_credit_de_tva_et_des_charges_nomment_leur_objet` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(TenantContext::class)` ; `app(DeclarerUnCreditDeTvaAction::class)` ; `->handle($proprietaire, $societe, '2026-11', -125000)` ; `$this->deposer($proprietaire, $societe, $this->saisie(champs: ['numero_piece' => 'Q-12', 'date_piece' => '2026-12-02']))` ; `app(GererLesTypesDeChargeAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $this->assertStringContainsString("{$objet} (identifiant {$cible})", $page)
4. $this->assertStringNotContainsString('Fiche (identifiant', $page)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
