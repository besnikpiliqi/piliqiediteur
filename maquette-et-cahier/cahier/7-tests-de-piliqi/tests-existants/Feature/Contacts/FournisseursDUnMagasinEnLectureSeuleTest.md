# `tests/Feature/Contacts/FournisseursDUnMagasinEnLectureSeuleTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (4)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 35 ; sorts : adapter 4

## `test_la_liste_et_la_fiche_se_lisent_sans_aucun_bouton_d_ecriture`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; aides : `proprietaireDe()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermerLyon2($fermeture)` ; `Livewire::test(ListFournisseurs::class)` ; `Livewire::test(ViewFournisseur::class, ['record' => $this->fournisseur->getRouteKey()])` ; `Livewire::test(CreateFournisseur::class)` ; `Livewire::test(EditFournisseur::class, ['record' => $this->fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursDUnMagasinEnLectureSeuleTest::fermerLyon2() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($this->lyon2->estEnLectureSeule()) ⟵ FournisseursDUnMagasinEnLectureSeuleTest::fermerLyon2()
3. ->assertSuccessful()
4. ->assertCanSeeTableRecords([$this->fournisseur])
5. ->assertActionHidden('create')
6. ->assertTableActionVisible('view', (string) $this->fournisseur->getKey())
7. ->assertTableActionHidden('edit', (string) $this->fournisseur->getKey())
8. ->assertSuccessful()
9. ->assertSee('Grossiste Lyonnais')
10. ->assertSee('Achats dans ce magasin')
11. ->assertSee((string) $this->achat->numero)
12. ->assertActionHidden('edit')
13. ->assertForbidden()
14. ->assertForbidden()
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_ou_modifier_un_fournisseur_depuis_ce_magasin_est_refuse_sans_rien_ecrire`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; aides : `proprietaireDe()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MESSAGE`.
- **Geste** : `$this->fermerLyon2($fermeture)` ; `app(CreerUneFicheAction::class)` ; `->handle($compte, Fournisseur::class, ['nom' => 'Grossiste forgé', 'pays' => 'FR'])` ; `app(ModifierUneFicheAction::class)` ; `->handle($compte, Fournisseur::query()->findOrFail($this->fournisseur->id), $lue, ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursDUnMagasinEnLectureSeuleTest::fermerLyon2() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($this->lyon2->estEnLectureSeule()) ⟵ FournisseursDUnMagasinEnLectureSeuleTest::fermerLyon2()
3. $this->assertThrows(fn () => app(CreerUneFicheAction::class)->handle($compte, Fournisseur::class, ['nom' => 'Grossiste forgé', 'pays' => 'FR']), LogicException::class, self::MESSAGE)
4. $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($compte, Fournisseur::query()->findOrFail($this->fournisseur->id), $lue, ['telephone' => '0400000000']), LogicException::class, self::MESSAGE)
5. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
6. $this->assertSame('0100000000', $contexte->runAsSociete($this->lyon1->societe, fn (): ?string => Fournisseur::query()->findOrFail($this->fournisseur->id)->telephone))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_autre_magasin_de_la_societe_modifie_toujours_la_fiche`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermerLyon2($fermeture)` ; `app(ModifierUneFicheAction::class)` ; `->handle($this->proprietaireDe($this->lyon1), Fournisseur::query()->findOrFail($this->fournisseur->id), $lue, ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursDUnMagasinEnLectureSeuleTest::fermerLyon2() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($this->lyon2->estEnLectureSeule()) ⟵ FournisseursDUnMagasinEnLectureSeuleTest::fermerLyon2()
3. $this->assertSame('0400000000', $contexte->runAsSociete($this->lyon1->societe, fn (): ?string => Fournisseur::query()->findOrFail($this->fournisseur->id)->telephone))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_achats_du_magasin_restent_comptes_dans_l_espace_de_la_societe`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermerLyon2($fermeture)` ; `Livewire::test(VoirFournisseurDeLaSociete::class, ['record' => $this->fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursDUnMagasinEnLectureSeuleTest::fermerLyon2() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($this->lyon2->estEnLectureSeule()) ⟵ FournisseursDUnMagasinEnLectureSeuleTest::fermerLyon2()
3. ->assertSuccessful()
4. ->assertSeeInOrder(['Lyon 2', $this->euros(10000), 'Total', $this->euros(10000)])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
