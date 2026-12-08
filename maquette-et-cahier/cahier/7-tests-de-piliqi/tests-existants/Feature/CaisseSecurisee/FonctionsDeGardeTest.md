# `tests/Feature/CaisseSecurisee/FonctionsDeGardeTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (4)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 25 ; sorts : adapter 3, garder 1

## `test_chaque_fonction_de_garde_fixe_son_chemin_de_recherche`

- **Ligne** : 37
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::select(<<<'SQL' select distinct p.proname as nom, coalesce(array_to_string(p.proconfig, '|'), '') as reglages from pg_trigger t join pg_proc p on…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertGreaterThan(20, count($fonctions), 'Le catalogue doit décrire les fonctions de garde.')
2. $this->assertSame([], $sansChemin, 'Ces fonctions de garde suivent le chemin de recherche de qui écrit.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_table_temporaire_des_comptes_ne_trompe_pas_la_garde_de_la_vente`

- **Ligne** : 62
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FonctionsDeGardeTest::paiementDuProprietaireDansUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString(GardesDeLaVente::MESSAGE, (string) $sansOmbre?->getMessage())
3. $this->assertSame('P0001', $avecOmbre?->errorInfo[0], 'Une table temporaire users fait accepter un paiement au nom du propriétaire.')
4. $this->assertStringContainsString(GardesDeLaVente::MESSAGE, $avecOmbre->getMessage())
5. $this->assertSame(0, DB::table('paiements')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_table_temporaire_des_comptes_au_faux_role_ne_trompe_pas_la_garde_de_la_vente`

- **Ligne** : 81
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FonctionsDeGardeTest::paiementDuProprietaireDansUnMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString(GardesDeLaVente::MESSAGE, (string) $sansOmbre?->getMessage())
3. $this->assertSame('P0001', $avecOmbre?->errorInfo[0], 'Une table temporaire users au faux rôle fait accepter un paiement au nom du propriétaire.')
4. $this->assertStringContainsString(GardesDeLaVente::MESSAGE, $avecOmbre->getMessage())
5. $this->assertSame(0, DB::table('paiements')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_table_temporaire_des_sequences_ne_trompe_pas_une_colonne_figee`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantit…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `DB::table('magasins')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('magasins.territoire : valeur figée, changement refusé', (string) $sansOmbre?->getMessage())
3. $this->assertSame('P0001', $avecOmbre?->errorInfo[0], 'Une table temporaire sequences_documents fait changer le territoire d\'un magasin qui a numéroté.')
4. $this->assertStringContainsString('magasins.territoire : valeur figée, changement refusé', $avecOmbre->getMessage())
5. $this->assertSame($magasin->territoire?->value, DB::table('magasins')->where('id', $magasin->id)->value('territoire'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
