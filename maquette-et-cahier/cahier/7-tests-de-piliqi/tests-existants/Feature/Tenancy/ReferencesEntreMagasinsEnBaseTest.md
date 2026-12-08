# `tests/Feature/Tenancy/ReferencesEntreMagasinsEnBaseTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (2)
- **Objet** : Isolation par la base, les modèles et la vérification de nuit.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 21 ; sorts : adapter 2

## `test_toute_reference_entre_deux_tables_d_un_magasin_est_une_cle_composee`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/SchemaReelTest` · `test_cles_composees_entre_tables_d_etablissement`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. self::assertCount(1, $colonnes, "{$reference['nom']} : une seule colonne désigne la ligne visée.") ⟵ ReferencesEntreMagasinsEnBaseTest::colonneDe()
2. $this->assertGreaterThanOrEqual(48, count($references), 'Le catalogue doit décrire toutes les références entre tables d\'un magasin.')
3. $this->assertSame([], $nonComposees, 'Ces références ne gardent pas la ligne visée dans le même magasin.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_qu_une_ligne_designe_une_ligne_d_un_autre_magasin`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/SchemaReelTest` · `test_cles_composees_entre_tables_d_etablissement`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `remplirLesMagasins()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('SET CONSTRAINTS ALL IMMEDIATE')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertCount(2, $dus) ⟵ ReferencesEntreMagasinsEnBaseTest::remplirLesMagasins()
4. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReferencesEntreMagasinsEnBaseTest::remplirLesMagasins() → ReferencesEntreMagasinsEnBaseTest::envoyerParEMail()
5. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { if (! $mail->envoi->is($envoi) || preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) !== 1) { return false; } $jeton = $trouve[1]; return true; }) ⟵ ReferencesEntreMagasinsEnBaseTest::remplirLesMagasins() → ReferencesEntreMagasinsEnBaseTest::envoyerParEMail()
6. $this->assertTrue(DB::statement('SET CONSTRAINTS ALL IMMEDIATE'))
7. self::assertCount(1, $colonnes, "{$reference['nom']} : une seule colonne désigne la ligne visée.") ⟵ ReferencesEntreMagasinsEnBaseTest::colonneDe()
8. $this->assertNotNull($source, "La préparation n'écrit aucune ligne de {$table} dans le magasin A.")
9. $this->assertNotEmpty($etrangeres, "La préparation n'écrit aucune ligne de {$reference['cible']} dans l'autre magasin.")
10. $this->assertInstanceOf(QueryException::class, $refus, "{$table}.{$colonne} accepte une ligne de {$reference['cible']} d'un autre magasin.")
11. $this->assertSame('23503', $refus->errorInfo[0] ?? null, "{$table}.{$colonne} : {$refus->getMessage()}")
12. $this->assertStringContainsString("\"{$reference['nom']}\"", (string) ($refus->errorInfo[2] ?? ''))
13. $this->assertNotEmpty($locales, "La préparation n'écrit qu'une ligne de {$reference['cible']} dans le magasin A.")
14. $this->assertSame([], array_keys(array_filter($acceptees, static fn (bool $acceptee): bool => ! $acceptee)), 'La même écriture vers une autre ligne du magasin A devrait passer.')
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
