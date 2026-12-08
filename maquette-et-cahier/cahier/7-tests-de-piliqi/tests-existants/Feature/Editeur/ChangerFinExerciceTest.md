# `tests/Feature/Editeur/ChangerFinExerciceTest.php`

- **Sort du fichier** : adapter
- **Module** : 19 (12)
- **Objet** : Procédures de l'éditeur.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 131 ; sorts : adapter 12

## `test_le_changement_legal_s_inscrit_dans_chaque_magasin_avec_sa_piece`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `DEPOT_AU_REGISTRE`, `EXPERT_COMPTABLE`, `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->vendre($lyon)` ; `$this->artisan('editeur:societe:changer-fin-exercice', [ 'societe' => (string) $societe->id, '--mois' => '6', '--fin-exercice-en-cours' => '2026-12-3…` ; `app(TenantContext::class)` ; `DB::table('changements_fin_exercice')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (20) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->expectsOutputToContain('Exercice en cours : du 01/01/2026 au 31/12/2026 (12 mois ; fin d\'origine le 31/12/2026).')
3. ->expectsOutputToContain('Exercice suivant : du 01/01/2027 au 30/06/2027 (6 mois).')
4. ->expectsOutputToContain('Organe de la décision : Assemblée générale extraordinaire.')
5. ->expectsOutputToContain('Expert-comptable consulté : Claire Martin, Cabinet Martin et associés.')
6. ->expectsQuestion('Nom de l\'opérateur', 'alice')
7. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice')
8. ->expectsOutputToContain('Date de clôture de l\'exercice changée : fin d\'exercice en juin, l\'exercice en cours finissant le 31/12/2026.')
9. ->assertSuccessful()
10. $this->assertSame(6, $societe->fresh()->mois_fin_exercice)
11. $this->assertContains(['parametre' => 'mois_fin_exercice', 'ancienne_valeur' => 12, 'nouvelle_valeur' => 6], $this->parametresJournalises($magasin))
12. $this->assertSame([12, 6, '2026-01-01', '2026-12-31', '2026-12-31', '2026-10-15', OrganeDeLaDecision::AssembleeGeneraleExtraordinaire, self::PIECE, self::DEPOT_AU_REGISTRE, self::EXPERT_COMPTABLE, self::JUSTIFICATION, ['alice']], [$changement->ancien_mois, $changement->nouveau_mois, $changement->debut_exercice_en_cours, $changement->fin_exercice_en_cours_avant, $changement->fin_exercice_en_cours_apres, $changement->decision_du, $changement->organe_de_la_decision, $changement->piece_reference, $changement->depot_au_registre, $changement->duree_validee_par, $changement->justification, $changement->operateur['operateurs']],)
13. $this->assertSame(['editeur', ['fin_exercice_en_cours' => '2026-12-31', 'mois_fin_exercice' => 12]], [$entree->origine, $entree->anciennes_valeurs])
14. $this->assertEquals(['mois_fin_exercice' => 6, 'fin_exercice_en_cours' => '2026-12-31', 'decision_du' => '2026-10-15', 'organe_de_la_decision' => 'assemblee_generale_extraordinaire', 'duree_validee_par' => self::EXPERT_COMPTABLE,], $entree->nouvelles_valeurs)
15. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('changements_fin_exercice')->update(['nouveau_mois' => 3])), QueryException::class, 'changements_fin_exercice : table en ajout seul, modification refusée')
16. $this->assertSame($signatures, array_intersect_key($this->signaturesDuRegistre($magasin), $signatures))
17. $this->assertSame(1, User::query() ->where('societe_id', $societe->id) ->where('role_societe', RoleSociete::Proprietaire->value) ->where('statut', StatutCompte::Actif->value) ->count()) ⟵ TestCase::assertUnSeulProprietaireActif()
18. $this->assertUnSeulProprietaireActif($societe)
19. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
20. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_effet_au_prochain_exercice_garde_la_fin_de_l_exercice_en_cours`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->changer($magasin->societe, 6, '2026-12-31', '2026-10-15')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['2026-01-01', '2026-12-31'], $this->exerciceEnCours($magasin->societe, '2026-11-02'))
3. $this->assertSame(['2027-01-01', '2027-06-30'], $this->exerciceEnCours($magasin->societe, '2027-01-15'))
4. $this->assertSame(['2027-07-01', '2028-06-30'], $this->exerciceEnCours($magasin->societe, '2027-07-01'))
5. $this->assertNotContains('fin_exercice_en_cours', array_column($this->parametresJournalises($magasin), 'parametre'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_de_l_exercice_en_cours_prend_la_date_du_proces_verbal`

- **Ligne** : 156
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->changer($magasin->societe, 6, '2026-11-30', '2026-10-15')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['2026-01-01', '2026-11-30'], $this->exerciceEnCours($magasin->societe, '2026-11-02'))
3. $this->assertSame(['2026-12-01', '2027-06-30'], $this->exerciceEnCours($magasin->societe, '2026-12-15'))
4. $this->assertContains(['parametre' => 'fin_exercice_en_cours', 'ancienne_valeur' => '2026-12-31', 'nouvelle_valeur' => '2026-11-30'], $this->parametresJournalises($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fin_avant_la_derniere_cloture_d_exercice_est_refusee`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->changer($magasin->societe, 6, '2025-12-31', '2026-10-15')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->changer($magasin->societe, 6, '2025-12-31', '2026-10-15'), LogicException::class, sprintf(ChangerFinExerciceAction::MESSAGE_EXERCICE_CLOS, '01/01/2026'))
3. $this->assertSame(12, $societe->fresh()->mois_fin_exercice) ⟵ ChangerFinExerciceTest::assertNothingChanged()
4. $this->assertSame(0, DB::table('changements_fin_exercice')->count()) ⟵ ChangerFinExerciceTest::assertNothingChanged()
5. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::FinExerciceChangee)) ⟵ ChangerFinExerciceTest::assertNothingChanged()
6. $this->assertNothingChanged($magasin->societe)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fin_qui_repousserait_la_cloture_est_refusee`

- **Ligne** : 188
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->changer($magasin->societe, 6, '2027-03-31', '2026-10-15')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->changer($magasin->societe, 6, '2027-03-31', '2026-10-15'), LogicException::class, 'Cette fin est postérieure à celle de l\'exercice en cours (31/12/2026) : elle repousserait une clôture obligatoire. PILIQI n\'accepte qu\'un exercice raccourci, terminé le dernier jour d\'un mois.')
3. $this->assertSame(12, $societe->fresh()->mois_fin_exercice) ⟵ ChangerFinExerciceTest::assertNothingChanged()
4. $this->assertSame(0, DB::table('changements_fin_exercice')->count()) ⟵ ChangerFinExerciceTest::assertNothingChanged()
5. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::FinExerciceChangee)) ⟵ ChangerFinExerciceTest::assertNothingChanged()
6. $this->assertNothingChanged($magasin->societe)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_decision_posterieure_a_la_fin_qu_elle_fixe_est_refusee`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->changer($magasin->societe, 6, '2026-09-30', '2026-10-15')` ; `$this->changer($magasin->societe, 6, '2026-12-31', '2026-11-20')` ; `$this->changer($magasin->societe, 6, '2026-09-30', '2026-09-15')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->changer($magasin->societe, 6, '2026-09-30', '2026-10-15'), LogicException::class, sprintf(ChangerFinExerciceAction::MESSAGE_DECISION_APRES_LA_FIN, '30/09/2026'))
3. $this->assertThrows(fn () => $this->changer($magasin->societe, 6, '2026-12-31', '2026-11-20'), LogicException::class, ChangerFinExerciceAction::MESSAGE_DECISION_FUTURE)
4. $this->assertSame(12, $societe->fresh()->mois_fin_exercice) ⟵ ChangerFinExerciceTest::assertNothingChanged()
5. $this->assertSame(0, DB::table('changements_fin_exercice')->count()) ⟵ ChangerFinExerciceTest::assertNothingChanged()
6. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::FinExerciceChangee)) ⟵ ChangerFinExerciceTest::assertNothingChanged()
7. $this->assertNothingChanged($magasin->societe)
8. $this->assertSame(['2026-10-01', '2027-06-30'], $this->exerciceEnCours($magasin->societe, '2026-11-02'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_exercices_d_un_jour_passe_se_reconstituent_par_l_historique_des_changements`

- **Ligne** : 226
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2027-02-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->changer($magasin->societe, 6, '2026-12-31', '2026-10-15')` ; `$this->changer($magasin->societe, 9, '2027-06-30', '2027-01-20')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['2025-01-01', '2025-12-31'], $this->exerciceEnCours($magasin->societe, '2025-06-15'))
3. $this->assertSame(['2026-01-01', '2026-12-31'], $this->exerciceEnCours($magasin->societe, '2026-05-01'))
4. $this->assertSame(['2027-01-01', '2027-06-30'], $this->exerciceEnCours($magasin->societe, '2027-03-01'))
5. $this->assertSame(['2027-07-01', '2027-09-30'], $this->exerciceEnCours($magasin->societe, '2027-08-01'))
6. $this->assertSame(['2027-10-01', '2028-09-30'], $this->exerciceEnCours($magasin->societe, '2027-10-01'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_refuse_sans_confirmation_ni_operateur_authentifie`

- **Ligne** : 248
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `EXPERT_COMPTABLE`, `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->vendre($magasin)` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:changer-fin-exercice', $societe, [...$parametres, '--confirmer' => '000000018'], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:changer-fin-exercice', $societe, [...$parametres, '--confirmer' => null, '--no-interaction' => t…` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:changer-fin-exercice', $societe, [...$parametres, '--no-interaction' => true], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:changer-fin-exercice', $societe, $parametres, [$operateur])` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:changer-fin-exercice', $societe, [...$parametres, '--fin-exercice-en-cours' => '2026-09-30'], [[…` ; `$this->lancerUneProcedureDeLEditeur('editeur:societe:changer-fin-exercice', $societe, [...$parametres, '--organe' => null], [['alice', 'secret-d-alic…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (35) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
3. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
4. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
5. ->assertFailed()
6. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
7. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
8. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
9. ->assertFailed()
10. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
11. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
12. ->expectsOutputToContain('ne se lance que dans un terminal interactif')
13. ->assertFailed()
14. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
15. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
16. ->expectsOutputToContain(RegistreDesOperateurs::MESSAGE_REFUS)
17. ->assertFailed()
18. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
19. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
20. ->expectsOutputToContain(sprintf(ChangerFinExerciceAction::MESSAGE_DECISION_APRES_LA_FIN, '30/09/2026'))
21. ->assertFailed()
22. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
23. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
24. ->expectsOutputToContain('Organe de la décision : inconnu, la procédure le refusera.')
25. ->expectsOutputToContain(ChangerFinExerciceAction::MESSAGE_ORGANE)
26. ->assertFailed()
27. $this->assertSame(12, $societe->fresh()->mois_fin_exercice) ⟵ ChangerFinExerciceTest::assertNothingChanged()
28. $this->assertSame(0, DB::table('changements_fin_exercice')->count()) ⟵ ChangerFinExerciceTest::assertNothingChanged()
29. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::FinExerciceChangee)) ⟵ ChangerFinExerciceTest::assertNothingChanged()
30. $this->assertNothingChanged($societe)
31. $this->assertSame($signatures, $this->signaturesDuRegistre($magasin))
32. $this->assertSame(1, User::query() ->where('societe_id', $societe->id) ->where('role_societe', RoleSociete::Proprietaire->value) ->where('statut', StatutCompte::Actif->value) ->count()) ⟵ TestCase::assertUnSeulProprietaireActif()
33. $this->assertUnSeulProprietaireActif($societe)
34. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
35. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_sans_expert_comptable_consulte_est_accepte`

- **Ligne** : 296
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `app(TenantContext::class)` ; `app(ChangerFinExerciceAction::class)` ; `->handle($magasin->societe->fresh(), 6, '2026-12-31', '2026-10-15', OrganeDeLaDecision::DecisionDesAssocies, ' ', null, $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([6, OrganeDeLaDecision::DecisionDesAssocies, null, null], [$magasin->societe->fresh()->mois_fin_exercice, $changement->organe_de_la_decision, $changement->duree_validee_par, $changement->depot_au_registre])
3. $this->assertEquals(['mois_fin_exercice' => 6, 'fin_exercice_en_cours' => '2026-12-31', 'decision_du' => '2026-10-15', 'organe_de_la_decision' => 'decision_des_associes', 'duree_validee_par' => null,], $entree->nouvelles_valeurs)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_sans_organe_de_la_decision_est_refuse`

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `EXPERT_COMPTABLE`.
- **Geste** : `app(ChangerFinExerciceAction::class)` ; `->handle($magasin->societe, 6, '2026-12-31', '2026-10-15', null, self::EXPERT_COMPTABLE, null, $this->editeur())` ; `->handle($magasin->societe, 6, '2026-12-31', '2026-10-15', OrganeDeLaDecision::AssocieUnique, str_repeat('a', 151), null, $this->editeur())` ; `->handle($magasin->societe, 6, '2026-12-31', '2026-10-15', OrganeDeLaDecision::AssocieUnique, null, str_repeat('a', 101), $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ChangerFinExerciceAction::class)->handle($magasin->societe, 6, '2026-12-31', '2026-10-15', null, self::EXPERT_COMPTABLE, null, $this->editeur()), LogicException::class, 'Indiquez l\'organe qui a décidé le changement, tel que le nomme le procès-verbal : assemblée générale extraordinaire, décision des associés, organe prévu par les statuts, associé unique ou entrepreneur individuel.',)
3. $this->assertThrows(fn () => app(ChangerFinExerciceAction::class)->handle($magasin->societe, 6, '2026-12-31', '2026-10-15', OrganeDeLaDecision::AssocieUnique, str_repeat('a', 151), null, $this->editeur()), LogicException::class, 'Le nom de l\'expert-comptable consulté compte 150 caractères au plus.',)
4. $this->assertThrows(fn () => app(ChangerFinExerciceAction::class)->handle($magasin->societe, 6, '2026-12-31', '2026-10-15', OrganeDeLaDecision::AssocieUnique, null, str_repeat('a', 101), $this->editeur()), LogicException::class, 'La référence du dépôt au registre compte 100 caractères au plus.',)
5. $this->assertSame(12, $societe->fresh()->mois_fin_exercice) ⟵ ChangerFinExerciceTest::assertNothingChanged()
6. $this->assertSame(0, DB::table('changements_fin_exercice')->count()) ⟵ ChangerFinExerciceTest::assertNothingChanged()
7. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::FinExerciceChangee)) ⟵ ChangerFinExerciceTest::assertNothingChanged()
8. $this->assertNothingChanged($magasin->societe)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mois_inchange_ou_une_fin_qui_n_est_pas_une_fin_de_mois_est_refuse`

- **Ligne** : 347
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->changer($magasin->societe, 12, '2026-12-31', '2026-10-15')` ; `$this->changer($magasin->societe, 6, '2026-11-15', '2026-10-15')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->changer($magasin->societe, 12, '2026-12-31', '2026-10-15'), LogicException::class, ChangerFinExerciceAction::MESSAGE_MOIS)
3. $this->assertThrows(fn () => $this->changer($magasin->societe, 6, '2026-11-15', '2026-10-15'), LogicException::class, 'La fin d\'un exercice est le dernier jour d\'un mois. PILIQI n\'accepte qu\'un exercice raccourci, terminé le dernier jour d\'un mois.')
4. $this->assertSame(12, $societe->fresh()->mois_fin_exercice) ⟵ ChangerFinExerciceTest::assertNothingChanged()
5. $this->assertSame(0, DB::table('changements_fin_exercice')->count()) ⟵ ChangerFinExerciceTest::assertNothingChanged()
6. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::FinExerciceChangee)) ⟵ ChangerFinExerciceTest::assertNothingChanged()
7. $this->assertNothingChanged($magasin->societe)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_hors_procedure_le_mois_reste_verrouille_apres_la_premiere_vente`

- **Ligne** : 361
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->changer($magasin->societe, 6, '2026-12-31', '2026-10-15')` ; `app(TenantContext::class)` ; `app(ModifierParametresFiscauxSocieteAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe->fresh(), ['mois_fin_exercice' => 3])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierParametresFiscauxSocieteAction::class)->handle($this->proprietaireDe($magasin), $magasin->societe->fresh(), ['mois_fin_exercice' => 3]), LogicException::class, 'Le mois de fin d\'exercice est verrouillé depuis la première vente',)
3. $this->assertSame(6, $magasin->societe->fresh()->mois_fin_exercice)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
