# `tests/Feature/Filament/BienvenueApercuTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (6), 14 (1)
- **Objet** : Tableau de bord de l'établissement et téléchargements.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 37 ; sorts : adapter 6, retirer 1

## `test_le_proprietaire_lit_proprietaire`

- **Ligne** : 23
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `User` ; aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(BienvenueApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BienvenueApercuTest::boutiqueLyon1() → TestCase::ouvrirUneSociete()
2. $bienvenue->assertSeeInOrder(['Bonjour Jeanne Dupont', 'Propriétaire de Ma Boutique SAS', 'Déconnexion'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_lit_administrateur`

- **Ligne** : 33
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(BienvenueApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BienvenueApercuTest::boutiqueLyon1() → TestCase::ouvrirUneSociete()
2. $bienvenue->assertSeeInOrder(['Bonjour '.$administrateur->name, 'Administrateur'])
3. ->assertDontSee('Propriétaire')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_lit_collaborateur_du_cabinet_et_le_nom_du_magasin`

- **Ligne** : 45
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(BienvenueApercu::class)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, ouvre le panneau d'un établissement de son client : c'est désormais interdit (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) »).
- **Ce que les assertions deviennent** : le même compte qui tape l'adresse du panneau d'un établissement de son client reçoit `page.introuvable` (« Page introuvable. », HTTP 404) ; ce qu'il lisait se lit dans le dossier du client, espace du cabinet (« Ventes et achats »), au module 14.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BienvenueApercuTest::boutiqueLyon1() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNotEmpty($collaborateur->societe->raison_sociale)
5. $bienvenue->assertSeeInOrder(['Bonjour '.$collaborateur->name, "Collaborateur du cabinet {$collaborateur->societe->raison_sociale} · {$magasin->nom}"])
6. ->assertDontSee('Propriétaire')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_lit_responsable_et_son_magasin`

- **Ligne** : 58
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(BienvenueApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BienvenueApercuTest::boutiqueLyon1() → TestCase::ouvrirUneSociete()
2. $bienvenue->assertSeeInOrder(['Bonjour Paul Martin', 'Responsable · Boutique Lyon 1'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_lit_vendeur`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(BienvenueApercu::class)` ; `$this->get(Dashboard::getUrl(panel: 'app', tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BienvenueApercuTest::boutiqueLyon1() → TestCase::ouvrirUneSociete()
2. $bienvenue->assertSeeInOrder(['Bonjour Paul Martin', 'Vendeur · Boutique Lyon 1'])
3. ->assertSeeInOrder(['Bonjour Paul Martin', 'Vendeur · Boutique Lyon 1'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_observateur_lit_observateur`

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(BienvenueApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ BienvenueApercuTest::boutiqueLyon1() → TestCase::ouvrirUneSociete()
2. $bienvenue->assertSeeInOrder(['Bonjour Paul Martin', 'Observateur · Boutique Lyon 1'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_et_le_role_s_affichent_echappes`

- **Ligne** : 100
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(BienvenueApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('Jeanne &lt;script&gt;alert(1)&lt;/script&gt;', $html)
3. $this->assertStringContainsString('Propriétaire de Dupont &lt;b&gt;et fils&lt;/b&gt;', $html)
4. $this->assertStringNotContainsString('<script>alert(1)</script>', $html)
5. $this->assertStringNotContainsString('<b>et fils</b>', $html)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
