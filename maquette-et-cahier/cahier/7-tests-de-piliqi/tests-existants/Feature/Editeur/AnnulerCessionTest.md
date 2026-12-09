# `tests/Feature/Editeur/AnnulerCessionTest.php`

- **Sort du fichier** : adapter
- **Module** : 25 (5)
- **Objet** : Procédures de l'éditeur.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 71 ; sorts : adapter 5

## `test_une_cession_annulee_rentre_le_stock_au_meme_cout_et_seulement_sans_operation_posterieure`

- **Ligne** : 60
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `produitEnStock()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 11:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AnnulerCessionAction::class)` ; `->handle($magasin->fresh(), $this->editeur())` ; `app(TenantContext::class)` ; `app(RouvrirMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), 'password')` ; `->handle($autre->fresh(), $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(MotifFermeture::Temporaire, $motif)
3. $this->assertSame($signatures, array_intersect_key($this->signaturesDuRegistre($magasin), $signatures))
4. $this->assertSame(1, User::query() ->where('societe_id', $societe->id) ->where('role_societe', RoleSociete::Proprietaire->value) ->where('statut', StatutCompte::Actif->value) ->count()) ⟵ TestCase::assertUnSeulProprietaireActif()
5. $this->assertUnSeulProprietaireActif($magasin->societe)
6. $this->assertSame([StatutMagasin::Ferme, MotifFermeture::Temporaire], [$magasin->fresh()->statut, $magasin->fresh()->motif_fermeture])
7. $this->assertSame([10, '2.5000'], [$carnet->fresh()->stock_quantite, $carnet->fresh()->cmup_ht])
8. $this->assertSame([[10, '2.5000']], MouvementStock::query()->where('type', TypeMouvementStock::EntreeAnnulationCession->value)->get()->map(fn (MouvementStock $entree): array => [$entree->quantite, $entree->cout_unitaire_ht])->all())
9. $this->assertContains(['parametre' => 'motif_fermeture', 'ancienne_valeur' => 'cession', 'nouvelle_valeur' => 'temporaire'], $this->parametresJournalises($magasin))
10. $this->assertSame(['editeur', ['motif' => 'temporaire', 'produits_rentres' => 1, 'valeur_stock_rentre_ht' => '25.00']], [$entree->origine, $entree->nouvelles_valeurs])
11. $this->assertSame(StatutMagasin::Actif, $magasin->fresh()->statut)
12. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('mouvements_stock')->insert($mouvement)), QueryException::class, GardesDuStock::REFUS_SANS_JUSTIFICATIF) ⟵ AnnulerCessionTest::ecrireUnMouvementApresLaCession()
13. $this->assertThrows(fn () => app(AnnulerCessionAction::class)->handle($autre->fresh(), $this->editeur()), LogicException::class, AnnulerCessionAction::MESSAGE_OPERATION_POSTERIEURE)
14. $this->assertTrue($autre->fresh()->aEteCede())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_seconde_annulation_ne_rentre_que_le_stock_de_la_derniere_cession`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `produitEnStock()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 11:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 12:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 13:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AnnulerCessionAction::class)` ; `->handle($magasin->fresh(), $this->editeur())` ; `app(RouvrirMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), 'password')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([7, '2.5000'], [$carnet->fresh()->stock_quantite, $carnet->fresh()->cmup_ht])
3. $this->assertSame([10, 7], MouvementStock::query()->where('type', TypeMouvementStock::EntreeAnnulationCession->value)->orderBy('id')->pluck('quantite')->all())
4. $this->assertSame(['motif' => 'temporaire', 'produits_rentres' => 1, 'valeur_stock_rentre_ht' => '17.50'], end($annulations)->nouvelles_valeurs)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_annule_la_cession_et_refuse_sans_confirmation_ni_deux_operateurs_authentifies`

- **Ligne** : 130
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->lancerUneProcedureDeLEditeur('editeur:magasin:annuler-cession', $societe, [...$parametres, '--confirmer' => '000000018'], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:magasin:annuler-cession', $societe, [...$parametres, '--confirmer' => null, '--no-interaction' => true],…` ; `$this->lancerUneProcedureDeLEditeur('editeur:magasin:annuler-cession', $societe, [...$parametres, '--no-interaction' => true], [])` ; `$this->lancerUneProcedureDeLEditeur('editeur:magasin:annuler-cession', $societe, $parametres, [['mallory', 'secret-de-mallory']], 2)` ; `$this->lancerUneProcedureDeLEditeur('editeur:magasin:annuler-cession', $societe, $parametres, [['alice', 'secret-d-alice'], ['alice', 'secret-d-alice…` ; `$this->lancerUneProcedureDeLEditeur('editeur:magasin:annuler-cession', $societe, [...$parametres, 'magasin' => 'AILLEURS'], [['alice', 'secret-d-alic…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (37) :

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
20. ->expectsOutputToContain('Cette procédure exige deux opérateurs distincts : rien n\'est fait.')
21. ->assertFailed()
22. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
23. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
24. ->expectsOutputToContain(AnnulerLaCession::MESSAGE_MAGASIN_INTROUVABLE)
25. ->assertFailed()
26. $this->assertTrue($magasin->fresh()->aEteCede())
27. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::CessionAnnulee))
28. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ AnnulerCessionTest::annulerParLaCommande() → TestCase::lancerUneProcedureDeLEditeur()
29. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ AnnulerCessionTest::annulerParLaCommande() → TestCase::lancerUneProcedureDeLEditeur()
30. ->expectsOutputToContain('Cession du magasin BOUT annulée : son stock est rentré, et il est fermé temporairement.')
31. ->assertSuccessful()
32. $this->assertSame(MotifFermeture::Temporaire, $magasin->fresh()->motif_fermeture)
33. $this->assertSame(['editeur', self::JUSTIFICATION, ['alice', 'bruno']], [$entree->origine, $entree->justification, $entree->operateur['operateurs']])
34. $this->assertSame(1, User::query() ->where('societe_id', $societe->id) ->where('role_societe', RoleSociete::Proprietaire->value) ->where('statut', StatutCompte::Actif->value) ->count()) ⟵ TestCase::assertUnSeulProprietaireActif()
35. $this->assertUnSeulProprietaireActif($societe)
36. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
37. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_annulation_rend_au_magasin_ferme_avant_sa_cession_son_motif_d_avant`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Cessation, 'password')` ; `app(AnnulerCessionAction::class)` ; `->handle($magasin->fresh(), $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(MotifFermeture::Cessation, app(AnnulerCessionAction::class)->handle($magasin->fresh(), $this->editeur()))
3. $this->assertTrue($magasin->fresh()->estFermePourCessation())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_operateurs_et_une_cession_sont_exiges`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 25
- **Clé** : à reprendre par le module 25
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `app(AnnulerCessionAction::class)` ; `->handle($magasin->fresh(), new InterventionDeLEditeur(self::JUSTIFICATION, self::PIECE, ['alice']))` ; `->handle($ouvert->fresh(), $this->editeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(AnnulerCessionAction::class)->handle($magasin->fresh(), new InterventionDeLEditeur(self::JUSTIFICATION, self::PIECE, ['alice'])), LogicException::class, AnnulerCessionAction::MESSAGE_DEUX_OPERATEURS)
3. $this->assertThrows(fn () => app(AnnulerCessionAction::class)->handle($ouvert->fresh(), $this->editeur()), LogicException::class, AnnulerCessionAction::MESSAGE_PAS_CEDE)
4. $this->assertTrue($magasin->fresh()->aEteCede())
5. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::CessionAnnulee))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
