# `tests/Feature/Contacts/FournisseursDeLEspaceDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (36)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 36 ; **assertions** (développées dans les aides) : 384 ; sorts : adapter 35, retirer 1

## `test_le_proprietaire_cree_modifie_archive_et_restaure_depuis_l_espace_de_la_societe`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$societe->id, 'Grossiste de la société', $proprietaire->id, $proprietaire->name, $proprietaire->id, $proprietaire->name, null, null], [$creee->societe_id, $creee->nom, $creee->cree_par, $creee->cree_par_nom, $creee->modifie_par, $creee->modifie_par_nom, $creee->cree_dans_magasin_id, $creee->modifie_dans_magasin_id],)
4. $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon1))
5. $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon2))
6. $this->assertSame([], $this->identifiantsVusDans($this->marseille))
7. $this->assertSame('0400000000', $modifiee->telephone)
8. $this->assertSame('0400000000', $this->relue($fiche)->telephone)
9. $this->assertNull($this->relue($fiche)->modifie_dans_magasin_id)
10. $this->assertTrue($this->relue($fiche)->trashed())
11. $this->assertSame([], $this->identifiantsVusDans($this->lyon1))
12. $this->assertSame([], $this->identifiantsVusDans($this->lyon2))
13. $this->assertFalse($this->relue($fiche)->trashed())
14. $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon1))
15. $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon2))
16. $this->assertSame([], $this->identifiantsVusDans($this->marseille))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_administrateur_coche_cree_modifie_archive_et_restaure_depuis_l_espace_de_la_societe`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$administrateur->id, $administrateur->name, null], [$this->relue($fiche)->cree_par, $this->relue($fiche)->cree_par_nom, $this->relue($fiche)->cree_dans_magasin_id])
4. $this->assertSame([$administrateur->id, '0400000000', null], [$this->relue($deLyon1)->modifie_par, $this->relue($deLyon1)->telephone, $this->relue($deLyon1)->modifie_dans_magasin_id])
5. $this->assertTrue($this->relue($deLyon1)->trashed())
6. $this->assertFalse($this->relue($deLyon1)->trashed())
7. $this->assertSame($administrateur->id, $this->relue($deLyon1)->modifie_par)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_administrateur_non_coche_est_refuse_pour_chacun_des_quatre_gestes`

- **Ligne** : 159
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows($tentative, AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertGestesRefuses()
4. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'), $compte->name) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertGestesRefuses()
5. $this->assertGestesRefuses($administrateur, $fiche, $archivee)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_administrateur_coche_suspendu_ou_retire_est_refuse_pour_chacun_des_quatre_gestes`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `administrateurCocheSuspendu()`, `administrateurCocheRetire()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(StatutCompte::Suspendu, $administrateur->statut) ⟵ FournisseursDeLEspaceDeLaSocieteTest::administrateurCocheSuspendu()
4. $this->assertTrue(DB::table('autorisations_societe')->where('user_id', $administrateur->id)->where('autorisation', AutorisationsSociete::FOURNISSEURS_GERER)->exists()) ⟵ FournisseursDeLEspaceDeLaSocieteTest::administrateurCocheSuspendu()
5. $this->assertSame(StatutCompte::Retire, $administrateur->statut) ⟵ FournisseursDeLEspaceDeLaSocieteTest::administrateurCocheRetire()
6. $this->assertThrows($tentative, AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertGestesRefuses()
7. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'), $compte->name) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertGestesRefuses()
8. $this->assertGestesRefuses($compte, $fiche, $archivee)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_un_vendeur_et_l_expert_comptable_de_la_societe_sont_refuses`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows($tentative, AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertGestesRefuses()
4. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'), $compte->name) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertGestesRefuses()
5. $this->assertGestesRefuses($compte, $fiche, $archivee)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_lie_est_toujours_refuse`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirUnCabinet()`, `lierLeCabinet()`, `collaborateur()`, `fournisseurCreeDans()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->lyon1)` ; `$this->archiverLeFournisseurDeLaSociete($archivee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows($tentative, AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertGestesRefuses()
6. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'), $compte->name) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertGestesRefuses()
7. $this->assertGestesRefuses($compte, $fiche, $archivee)
8. $this->assertThrows(fn () => $this->espace()->creer($proprietaireDuCabinet, $cabinet, ['nom' => 'Grossiste du cabinet', 'pays' => 'FR']), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE)
9. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_case_retiree_ou_cochee_prend_effet_au_geste_suivant`

- **Ligne** : 238
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierAdministrateurAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $this->espace()->archiver($administrateur, $societe, $fiche), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE)
4. $this->assertFalse($this->relue($fiche)->trashed())
5. $this->assertFalse($this->relue($fiche)->trashed())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_autorisation_n_est_jamais_precochee_et_le_proprietaire_l_a_sans_case`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `ouvrirUnCabinet()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame('Gérer les fournisseurs de la société', AutorisationsSociete::libelles()[AutorisationsSociete::FOURNISSEURS_GERER])
6. $this->assertNotContains(AutorisationsSociete::FOURNISSEURS_GERER, AutorisationsSociete::modeleDeLAdministrateur())
7. $this->assertContains(AutorisationsSociete::FOURNISSEURS_GERER, AutorisationsSociete::toutes())
8. $this->assertNotContains(AutorisationsSociete::FOURNISSEURS_GERER, AutorisationsSociete::duProprietaireDUnCabinet())
9. $this->assertFalse($administrateur->refresh()->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER))
10. $this->assertTrue($this->proprietaireDe($this->lyon1)->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER))
11. $this->assertFalse($this->proprietaireDuCabinet($cabinet)->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_la_case_a_tout_compte_qui_n_est_pas_administrateur`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirUnCabinet()`, `collaborateur()`, `administrateur()`, `responsable()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_AUTORISATION_DE_SOCIETE`.
- **Geste** : `DB::table('autorisations_societe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('autorisations_societe')->insert(['societe_id' => $compte->societe_id, 'user_id' => $compte->id, 'autorisation' => AutorisationsSociete::FOURNISSEURS_GERER])), QueryException::class, self::REFUS_AUTORISATION_DE_SOCIETE,)
6. $this->assertTrue(DB::table('autorisations_societe')->insert(['societe_id' => $administrateur->societe_id, 'user_id' => $administrateur->id, 'autorisation' => AutorisationsSociete::FOURNISSEURS_GERER]))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_n_accepte_hors_d_un_magasin_que_le_proprietaire_et_l_administrateur_coche`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()`, `administrateur()`, `responsable()`, `membre()`, `administrateurCocheSuspendu()`, `inscrireUneFicheHorsDUnMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_CREATION_HORS_D_UN_MAGASIN`, `REFUS_ECRITURE_HORS_D_UN_MAGASIN`.
- **Geste** : `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(StatutCompte::Suspendu, $administrateur->statut) ⟵ FournisseursDeLEspaceDeLaSocieteTest::administrateurCocheSuspendu()
4. $this->assertTrue(DB::table('autorisations_societe')->where('user_id', $administrateur->id)->where('autorisation', AutorisationsSociete::FOURNISSEURS_GERER)->exists()) ⟵ FournisseursDeLEspaceDeLaSocieteTest::administrateurCocheSuspendu()
5. $this->assertTrue($this->inscrireUneFicheHorsDUnMagasin($compte->id), $compte->name)
6. $this->assertSame(1, $this->ecrireLaFicheHorsDUnMagasin($existante, $compte->id), $compte->name)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin($compte->id)), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN)
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireLaFicheHorsDUnMagasin($existante, $compte->id)), QueryException::class, self::REFUS_ECRITURE_HORS_D_UN_MAGASIN)
9. $this->assertThrows($this->dansUnPointDeSauvegarde($this->sansFigerLaNaissance(fn (): int => DB::table('fournisseurs')->where('id', $existante->id)->update(['cree_par' => $compte->id, 'cree_dans_magasin_id' => null]))), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN)
10. $this->assertSame(['fournisseurs_cree_dans_magasin_id_figee' => 'O', 'fournisseurs_cree_par_figee' => 'O'], DB::table('pg_trigger')->whereIn('tgname', ['fournisseurs_cree_dans_magasin_id_figee', 'fournisseurs_cree_par_figee'])->orderBy('tgname')->pluck('tgenabled', 'tgname')->all(), 'Le point de sauvegarde annulé remet en service les déclencheurs qui figent la naissance de la fiche.',)
11. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin(null)), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN)
12. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireLaFicheHorsDUnMagasin($existante, null)), QueryException::class, self::REFUS_ECRITURE_HORS_D_UN_MAGASIN)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_hors_d_un_magasin_un_compte_d_un_cabinet`

- **Ligne** : 362
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirUnCabinet()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()`, `inscrireUneFicheHorsDUnMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_CREATION_HORS_D_UN_MAGASIN`.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->lyon1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin($compte->id, $societe)), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_le_magasin_d_une_autre_societe_et_le_compte_d_une_autre_societe`

- **Ligne** : 379
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()`, `inscrireUneFicheHorsDUnMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_CREATION_HORS_D_UN_MAGASIN`.
- **Geste** : `DB::statement('ALTER TABLE fournisseurs DISABLE TRIGGER USER')` ; `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin($etranger->id, $this->lyon1->societe_id)), QueryException::class, self::REFUS_CREATION_HORS_D_UN_MAGASIN)
4. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
5. $this->assertStringContainsString("\"{$table}_societe_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
6. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'une autre société.") ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
7. $this->assertRefuseeParLaCleDeLaSociete(function () use ($fiche, $colonne): int { DB::statement('ALTER TABLE fournisseurs DISABLE TRIGGER USER'); return DB::table('fournisseurs')->where('id', $fiche->id)->update([$colonne => $this->marseille->id]); }, 'fournisseurs', $colonne)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_archive_et_restaure_hors_d_un_magasin_au_nom_du_proprietaire_ou_de_l_administrateur_coche`

- **Ligne** : 402
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->changerLArchivageDansLaTable($fiche, true, $compte->id)` ; `$this->changerLArchivageDansLaTable($fiche, false, $compte->id)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(1, $this->changerLArchivageDansLaTable($fiche, true, $compte->id), $compte->name)
4. $this->assertSame([true, $compte->id, null], $this->etatDeLArchivage($fiche), $compte->name)
5. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
6. $this->assertSame(1, $this->changerLArchivageDansLaTable($fiche, false, $compte->id), $compte->name)
7. $this->assertSame([false, $compte->id, null], $this->etatDeLArchivage($fiche), $compte->name)
8. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_accepte_l_ecriture_d_une_fiche_archivee_hors_d_un_magasin_sans_toucher_a_son_archivage`

- **Ligne** : 420
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()`, `administrateur()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_ECRITURE_HORS_D_UN_MAGASIN`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fiche)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(1, $this->ecrireLaFicheHorsDUnMagasin($fiche, $compte->id), $compte->name)
4. $this->assertSame([true, $compte->id, null], $this->etatDeLArchivage($fiche), $compte->name)
5. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireLaFicheHorsDUnMagasin($fiche, $compte->id)), QueryException::class, self::REFUS_ECRITURE_HORS_D_UN_MAGASIN)
7. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_l_archivage_et_la_restauration_au_nom_d_un_compte_qui_ne_gere_pas_les_fournisseurs`

- **Ligne** : 452
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsable()`, `membre()`, `administrateur()`, `administrateurCocheSuspendu()`, `administrateurCocheRetire()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `$this->changerLArchivageDansLaTable($active, true, $compte)` ; `$this->changerLArchivageDansLaTable($archivee, false, $compte)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(StatutCompte::Suspendu, $administrateur->statut) ⟵ FournisseursDeLEspaceDeLaSocieteTest::administrateurCocheSuspendu()
4. $this->assertTrue(DB::table('autorisations_societe')->where('user_id', $administrateur->id)->where('autorisation', AutorisationsSociete::FOURNISSEURS_GERER)->exists()) ⟵ FournisseursDeLEspaceDeLaSocieteTest::administrateurCocheSuspendu()
5. $this->assertSame(StatutCompte::Retire, $administrateur->statut) ⟵ FournisseursDeLEspaceDeLaSocieteTest::administrateurCocheRetire()
6. $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertArchivageRefuse()
7. $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($active, true, $compte))
8. $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertArchivageRefuse()
9. $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($archivee, false, $compte))
10. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_l_archivage_et_la_restauration_au_nom_d_un_compte_d_un_cabinet`

- **Ligne** : 483
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirUnCabinet()`, `lierLeCabinet()`, `collaborateur()`, `fournisseurCreeDans()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->lyon1)` ; `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `$this->changerLArchivageDansLaTable($active, true, $compte->id)` ; `$this->changerLArchivageDansLaTable($archivee, false, $compte->id)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertArchivageRefuse()
6. $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($active, true, $compte->id))
7. $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertArchivageRefuse()
8. $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($archivee, false, $compte->id))
9. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_l_archivage_et_la_restauration_ecrits_dans_un_magasin_meme_au_nom_du_proprietaire`

- **Ligne** : 514
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `fournisseurCreeDans()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierUneFicheAction::class)` ; `->handle($proprietaire, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000'])` ; `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `$this->changerLArchivageDansLaTable($active, true, $compte->id, $magasin->id)` ; `$this->changerLArchivageDansLaTable($archivee, false, $compte->id, $magasin->id)` ; `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([false, $proprietaire->id, $this->lyon2->id], $this->etatDeLArchivage($modifieeDansLyon2))
4. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
5. $this->assertSame([true, $proprietaire->id, null], $this->etatDeLArchivage($archivee))
6. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
7. $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertArchivageRefuse()
8. $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($active, true, $compte->id, $magasin->id))
9. $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertArchivageRefuse()
10. $this->assertArchivageRefuse(fn (): int => $this->changerLArchivageDansLaTable($archivee, false, $compte->id, $magasin->id))
11. $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertArchivageRefuse()
12. $this->assertArchivageRefuse(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update(['deleted_at' => now()]))
13. $this->assertThrows($this->dansUnPointDeSauvegarde($ecriture), QueryException::class, self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ⟵ FournisseursDeLEspaceDeLaSocieteTest::assertArchivageRefuse()
14. $this->assertArchivageRefuse(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->deleteQuietly())
15. $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->delete(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
16. $this->assertThrows(fn (): bool => Fournisseur::withTrashed()->findOrFail($archivee->id)->restore(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
17. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_refuse_d_etre_archivee_ou_restauree_par_delete_ou_restore`

- **Ligne** : 563
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([[false, $proprietaire->id, null], [true, $proprietaire->id, null]], [$this->etatDeLArchivage($active), $this->etatDeLArchivage($archivee)])
4. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
5. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
6. $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->delete(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
7. $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->forceDelete(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
8. $this->assertThrows(fn (): bool => Fournisseur::withTrashed()->findOrFail($archivee->id)->restore(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
9. $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->delete(), LogicException::class, Fournisseur::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE)
10. $this->assertThrows(fn (): ?bool => Fournisseur::query()->findOrFail($active->id)->forceDelete(), LogicException::class, Fournisseur::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE)
11. $this->assertThrows(fn (): bool => Fournisseur::withTrashed()->findOrFail($archivee->id)->restore(), LogicException::class, Fournisseur::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE)
12. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
13. $this->assertSame([[true, $proprietaire->id, null], [false, $proprietaire->id, null]], [$this->etatDeLArchivage($active), $this->etatDeLArchivage($archivee)])
14. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
15. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_la_suppression_definitive_d_une_fiche_sans_achat_ni_produit_meme_au_nom_du_proprietaire`

- **Ligne** : 611
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `DB::table('fournisseurs')` ; `DB::delete('delete from fournisseurs where id = ?', [$fiche->id])` ; `DB::unprepared('delete from fournisseurs where id = '.(int) $fiche->id)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([[false, $proprietaire->id, null], [true, $proprietaire->id, null]], [$this->etatDeLArchivage($active), $this->etatDeLArchivage($archivee)])
4. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
5. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
6. $this->assertSame([0, 0], [DB::table('produits')->whereIn('fournisseur_id', $fiches)->count(), DB::table('factures_achat')->whereIn('fournisseur_id', $fiches)->count()])
7. $this->assertThrows(fn (): ?bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->forceDelete(), LogicException::class, Fournisseur::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE)
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): ?bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->forceDeleteQuietly()), QueryException::class, $refus)
9. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): mixed => Fournisseur::withTrashed()->whereKey($fiche->id)->forceDelete()), QueryException::class, $refus)
10. $this->assertThrows(fn (): ?bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->forceDelete(), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
11. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): ?bool => Fournisseur::withTrashed()->findOrFail($fiche->id)->forceDeleteQuietly()), QueryException::class, $refus)
12. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->delete()), QueryException::class, $refus)
13. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::delete('delete from fournisseurs where id = ?', [$fiche->id])), QueryException::class, $refus)
14. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::unprepared('delete from fournisseurs where id = '.(int) $fiche->id)), QueryException::class, $refus)
15. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('fournisseurs')->truncate()), QueryException::class, 'fournisseurs : vidage refusé')
16. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_fiche_de_fournisseur_qui_nait_archivee`

- **Ligne** : 655
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `fournisseurCreeDans()`, `inscrireUneFicheHorsDUnMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): Fournisseur => $this->fournisseurCreeDans($this->lyon1, ['nom' => 'Grossiste fermé', 'deleted_at' => now()])), QueryException::class, $refus)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $this->inscrireUneFicheHorsDUnMagasin($proprietaire->id, null, true)), QueryException::class, $refus)
5. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
6. $this->assertTrue($this->inscrireUneFicheHorsDUnMagasin($proprietaire->id))
7. $this->assertSame(1, DB::table('fournisseurs')->where('nom', 'Grossiste forgé')->whereNull('deleted_at')->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_changer_la_societe_d_une_fiche`

- **Ligne** : 676
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('fournisseurs')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([null, null], [$this->relue($fiche)->cree_dans_magasin_id, $this->relue($fiche)->modifie_dans_magasin_id])
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update(['societe_id' => $this->marseille->societe_id])), QueryException::class, $refus)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => app(TenantContext::class)->runAsSociete($this->lyon1->societe, fn (): bool => Fournisseur::query()->findOrFail($fiche->id)->forceFill(['societe_id' => $this->marseille->societe_id])->save())), QueryException::class, $refus)
6. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
7. $this->assertSame([$fiche->id], $this->identifiantsVusDans($this->lyon1))
8. $this->assertSame([], $this->identifiantsVusDans($this->marseille))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_changer_la_naissance_d_une_fiche`

- **Ligne** : 702
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()`, `fournisseurCreePar()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::table('fournisseurs')` ; `DB::update("update fournisseurs set {$colonne} = ? where id = ?", [$valeur, $fiche->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$lucie->id, 'Lucie Garnier', $this->lyon1->id], [$this->relue($deLyon1)->cree_par, $this->relue($deLyon1)->cree_par_nom, $this->relue($deLyon1)->cree_dans_magasin_id])
4. $this->assertSame([null, null, $this->lyon1->id], [$this->relue($sansAuteur)->cree_par, $this->relue($sansAuteur)->cree_par_nom, $this->relue($sansAuteur)->cree_dans_magasin_id])
5. $this->assertSame([$proprietaire->id, null], [$this->relue($deLaSociete)->cree_par, $this->relue($deLaSociete)->cree_dans_magasin_id])
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update([$colonne => $valeur])), QueryException::class, $refus)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::update("update fournisseurs set {$colonne} = ? where id = ?", [$valeur, $fiche->id])), QueryException::class, $refus)
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update([$colonne => $valeur, 'modifie_par' => $proprietaire->id, 'modifie_par_nom' => $proprietaire->name, 'modifie_dans_magasin_id' => null, 'updated_at' => now(),])), QueryException::class, $refus)
9. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => app(TenantContext::class)->runAsSociete($this->lyon1->societe, fn (): bool => Fournisseur::query()->findOrFail($deLyon1->id)->noterSonAuteur($proprietaire)->forceFill(['cree_dans_magasin_id' => null])->save())), QueryException::class, $figee('cree_dans_magasin_id'))
10. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
11. $this->assertSame(1, DB::table('fournisseurs')->where('id', $deLyon1->id)->update(['cree_par' => $lucie->id, 'cree_par_nom' => 'Lucie Garnier', 'cree_dans_magasin_id' => $this->lyon1->id, 'created_at' => $creeeLe, 'telephone' => '0400000000',]))
12. $this->assertSame([$lucie->id, 'Lucie Garnier', $this->lyon1->id, $creeeLe, '0400000000'], [(int) DB::table('fournisseurs')->where('id', $deLyon1->id)->value('cree_par'), DB::table('fournisseurs')->where('id', $deLyon1->id)->value('cree_par_nom'), (int) DB::table('fournisseurs')->where('id', $deLyon1->id)->value('cree_dans_magasin_id'), DB::table('fournisseurs')->where('id', $deLyon1->id)->value('created_at'), DB::table('fournisseurs')->where('id', $deLyon1->id)->value('telephone')],)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_archivage_et_la_restauration_ecrivent_leur_auteur_dans_la_meme_mise_a_jour_que_leur_date`

- **Ligne** : 760
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerUneFicheAction::class)` ; `->handle($responsable, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([false, $responsable->id, $this->lyon1->id], $this->etatDeLArchivage($fiche))
4. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
5. $this->assertCount(1, $archivage)
6. $this->assertStringContainsString("\"{$colonne}\" = ?", $archivage[0], $colonne)
7. $this->assertSame([true, $administrateur->id, null], $this->etatDeLArchivage($fiche))
8. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
9. $this->assertSame($administrateur->name, $this->relue($fiche)->modifie_par_nom)
10. $this->assertCount(1, $restauration)
11. $this->assertStringContainsString("\"{$colonne}\" = ?", $restauration[0], $colonne)
12. $this->assertSame([false, $proprietaire->id, null], $this->etatDeLArchivage($fiche))
13. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
14. $this->assertSame($proprietaire->name, $this->relue($fiche)->modifie_par_nom)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_n_archive_ni_ne_restaure_jamais_un_fournisseur`

- **Ligne** : 794
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `administrateur()`, `responsable()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archivee)` ; `app(ArchiverUneFicheAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertFalse(Gate::forUser($compte)->allows('delete', $fiche))
4. $this->assertFalse(Gate::forUser($compte)->allows('deleteAny', Fournisseur::class))
5. $this->assertFalse(Gate::forUser($compte)->allows('restore', Fournisseur::withTrashed()->findOrFail($archivee->id)))
6. $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->archiver($compte, Fournisseur::query()->findOrFail($fiche->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
7. $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->restaurer($compte, Fournisseur::withTrashed()->findOrFail($archivee->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
8. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_policy_de_l_espace_de_la_societe_suit_le_droit_et_la_societe`

- **Ligne** : 823
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `administrateur()`, `proprietaireDe()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame($permis, Gate::forUser($compte)->allows($geste, $fiche), "{$nom} : {$geste}")
4. $this->assertFalse(Gate::forUser($compte)->allows($geste, $deMarseille), "{$nom} : {$geste} sur une fiche d'une autre société")
5. $this->assertSame($permis, Gate::forUser($compte)->allows('create', Fournisseur::class), "{$nom} : create")
6. $this->assertSame($permis, Gate::forUser($compte)->allows('deleteAny', Fournisseur::class), "{$nom} : deleteAny")
7. $this->assertFalse(Gate::forUser($compte)->allows('forceDelete', $fiche), "{$nom} : forceDelete")
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_sans_magasin_ne_cree_aucun_fournisseur_depuis_son_espace`

- **Ligne** : 855
- **Sort** : retirer
- **Module** : 4
- **Clé** : —
- **Données de départ** : préparation : setUp ; fabriques : `User`, `Societe (commeApresLInscription)` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test part d'une société inscrite sans aucun établissement : cet état n'existe plus (`societe-et-etablissements.md`, « Société et établissements » : « naît avec au moins un établissement (décision du 08/12/2026) » ; module 1, `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »)).
- **Ce que les assertions deviennent** : l'inscription crée le ou les établissements cochés (module 1, `PremierEtablissementTest`) ; aucun écran ni aucune redirection « aucun établissement » ne sert à une société ; le cas réel qui reste, un compte sans établissement actif (tous fermés, ou aucun dans sa portée), est celui des tests « sans établissement actif ».
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $this->espace()->creer($proprietaire, $proprietaire->societe, ['nom' => 'Grossiste forgé', 'pays' => 'FR']), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_SANS_MAGASIN)
4. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_ne_touche_jamais_les_fournisseurs_d_une_autre`

- **Ligne** : 872
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows($geste, LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_INTROUVABLE)
4. $this->assertThrows(fn () => $this->espace()->archiver($proprietaireDeMarseille, $this->lyon1->societe, $deLyon), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE)
5. $this->assertThrows(fn () => $this->espace()->creer($proprietaireDeMarseille, $this->lyon1->societe, ['nom' => 'Grossiste forgé', 'pays' => 'FR']), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE)
6. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
7. $this->assertSame([$this->marseille->societe_id, null], [$this->relue($forgee)->societe_id, $this->relue($forgee)->cree_dans_magasin_id])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_refus_d_etat_disent_pourquoi`

- **Ligne** : 906
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $this->espace()->restaurer($proprietaire, $societe, $fiche), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_PAS_ARCHIVE)
4. $this->assertThrows(fn () => $this->espace()->modifier($proprietaire, $societe, $fiche, $luParLEcran, ['telephone' => '0300000000']), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_PERIMEE)
5. $this->assertSame('0200000000', $this->relue($fiche)->telephone)
6. $this->assertThrows(fn () => $this->espace()->archiver($proprietaire, $societe, $fiche), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_DEJA_ARCHIVE)
7. $this->assertThrows(fn () => $this->espace()->modifier($proprietaire, $societe, $fiche, $luALArchive, ['telephone' => '0400000000']), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_PERIMEE)
8. $this->assertSame([true, '0300000000'], [$this->relue($fiche)->trashed(), $this->relue($fiche)->telephone])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_modification_qui_ne_change_rien_n_ecrit_rien`

- **Ligne** : 937
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
4. $this->assertSame([$fiche->id, '0400000000', $fiche->id, '0400000000'], [$sansCorrection->id, $sansCorrection->telephone, $dejaFaite->id, $dejaFaite->telephone])
5. $this->assertSame([false, $proprietaire->id, null], $this->etatDeLArchivage($fiche))
6. $this->assertNotNull($ligne) ⟵ FournisseursDeLEspaceDeLaSocieteTest::etatDeLArchivage()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_archivee_se_modifie_depuis_l_espace_et_reste_archivee`

- **Ligne** : 964
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fiche, $proprietaire)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertNotNull($archiveeLe)
4. $this->assertTrue($modifiee->trashed(), $auteur->name)
5. $this->assertSame([true, $telephone, $auteur->id, null], [$relue->trashed(), $relue->telephone, $relue->modifie_par, $relue->modifie_dans_magasin_id], $auteur->name)
6. $this->assertSame($archiveeLe, DB::table('fournisseurs')->where('id', $fiche->id)->value('deleted_at'), $auteur->name)
7. $this->assertSame([], $this->identifiantsVusDans($this->lyon1), $auteur->name)
8. $this->assertSame([], $this->identifiantsVusDans($this->lyon2), $auteur->name)
9. $this->assertSame(['fournisseur_archive', 'fournisseur_modifie', 'fournisseur_modifie'], array_column($entrees, 'action'))
10. $this->assertSame([$proprietaire->id, $administrateur->id], [$entrees[1]['auteur'], $entrees[2]['auteur']])
11. $this->assertSame([null, null], [$entrees[1]['magasin'], $entrees[2]['magasin']])
12. $this->assertSame([[['telephone' => '0100000000'], ['telephone' => '0200000000']], [['telephone' => '0200000000'], ['telephone' => '0300000000']]], [[$entrees[1]['anciennes'], $entrees[1]['nouvelles']], [$entrees[2]['anciennes'], $entrees[2]['nouvelles']]],)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ne_montre_ni_ne_modifie_une_fiche_archivee`

- **Ligne** : 1002
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fiche)` ; `app(ModifierUneFicheAction::class)` ; `->handle($compte, $archivee, $lue, ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertNull(Fournisseur::query()->find($fiche->id))
4. $this->assertFalse(Gate::forUser($compte)->allows('update', $archivee))
5. $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($compte, $archivee, $lue, ['telephone' => '0400000000']), LogicException::class, ModifierUneFicheAction::REFUS_FOURNISSEUR_ARCHIVE)
6. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
7. $this->assertSame(['0100000000', true], [$this->relue($fiche)->telephone, $this->relue($fiche)->trashed()])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_est_unique_dans_la_societe_depuis_l_espace_et_libre_ailleurs`

- **Ligne** : 1032
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerUneFicheAction::class)` ; `->handle($this->proprietaireDe($this->lyon2), Fournisseur::class, ['nom' => 'Autre grossiste', 'siret' => $siret, 'pays' => 'FR'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $this->espace()->creer($proprietaire, $this->lyon1->societe, ['nom' => 'Autre grossiste', 'siret' => $siret, 'pays' => 'FR']), SiretDeFournisseurDejaPris::class, DoublonDUneFiche::SIRET_PRIS)
4. $this->assertThrows(fn () => $this->espace()->creer($proprietaire, $this->lyon1->societe, ['nom' => 'Autre grossiste', 'siret' => $siret, 'pays' => 'FR']), SiretDeFournisseurDejaPris::class, DoublonDUneFiche::SIRET_PRIS)
5. $this->assertThrows(function () use ($siret): void { app(TenantContext::class)->runAs($this->lyon2, fn (): Fournisseur => app(CreerUneFicheAction::class)->handle($this->proprietaireDe($this->lyon2), Fournisseur::class, ['nom' => 'Autre grossiste', 'siret' => $siret, 'pays' => 'FR'])); }, LogicException::class, 'Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer.')
6. $this->assertSame(1, DB::table('fournisseurs')->where('societe_id', $this->lyon1->societe_id)->count())
7. $this->assertSame($siret, $this->relue($accepte)->siret)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_suspendue_ne_gere_plus_ses_fournisseurs`

- **Ligne** : 1056
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows($geste, LogicException::class, $message)
4. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_journal_d_audit_garde_les_quatre_gestes_de_l_espace_de_la_societe`

- **Ligne** : 1087
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ACTIONS_AUDITEES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(self::ACTIONS_AUDITEES, array_column($entrees, 'action'))
4. $this->assertSame([null, $proprietaire->id, 'fournisseur#'.$fiche->id], [$entree['magasin'], $entree['auteur'], $entree['cible']], $entree['action'])
5. $this->assertSame($societe->id, $entree['societe'])
6. $this->assertNull($entrees[0]['anciennes'])
7. $this->assertSame(['Grossiste Lyonnais', '73282932000074', '0100000000'], [$entrees[0]['nouvelles']['nom'] ?? null, $entrees[0]['nouvelles']['siret'] ?? null, $entrees[0]['nouvelles']['telephone'] ?? null])
8. $this->assertSame([['telephone' => '0100000000'], ['telephone' => '0400000000']], [$entrees[1]['anciennes'], $entrees[1]['nouvelles']])
9. $this->assertSame([['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074']], [$entrees[2]['nouvelles']])
10. $this->assertSame([['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074']], [$entrees[3]['nouvelles']])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_journal_d_audit_garde_les_gestes_des_magasins_dans_leur_chaine_et_rien_d_un_refus`

- **Ligne** : 1118
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerUneFicheAction::class)` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR'])` ; `app(ModifierUneFicheAction::class)` ; `->handle($proprietaire, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000'])` ; `app(ArchiverUneFicheAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->archiver($proprietaire, Fournisseur::query()->findOrFail($fiche->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
4. $this->assertThrows(fn () => $this->espace()->archiver($responsable, $this->lyon1->societe, $fiche), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE)
5. $this->assertSame(['fournisseur_cree', 'fournisseur_modifie'], array_column($entrees, 'action'))
6. $this->assertSame([$this->lyon1->id, $this->lyon2->id], array_column($entrees, 'magasin'))
7. $this->assertSame($avant, $this->instantaneDesTables('journal_audit'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_d_achat_ne_se_valide_qu_apres_la_restauration_par_la_societe`

- **Ligne** : 1147
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5]], ['date_facture' => '2026-10-09'])` ; `$this->archiverLeFournisseurDeLaSociete($fournisseur, $administrateur)` ; `->set($this->lyon2)` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon), LogicException::class, $refus)
4. $this->assertSame(StatutFactureAchat::Brouillon, $brouillon->fresh()?->statut)
5. $this->assertStringNotContainsStringIgnoringCase('lyon 1', $refus)
6. $this->assertSame(StatutFactureAchat::Validee, app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon)->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
