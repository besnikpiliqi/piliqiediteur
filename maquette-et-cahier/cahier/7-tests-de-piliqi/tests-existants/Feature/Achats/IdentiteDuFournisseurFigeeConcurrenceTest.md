# `tests/Feature/Achats/IdentiteDuFournisseurFigeeConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (2)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 20 ; sorts : adapter 2

## `test_une_modification_d_un_autre_magasin_attend_la_validation_qui_fige_l_ancienne_identite`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVELLE`, `ANCIENNE`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($lyon2Id))` ; `app(ModifierUneFicheAction::class)` ; `->handle(User::query()->findOrFail($responsableId), Fournisseur::query()->findOrFail($ficheId), $lue, self::NOUVELLE)` ; `app(ValiderFactureAchatAction::class)` ; `->handle($monde['valideur'], $monde['brouillon'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteDuFournisseurFigeeConcurrenceTest::lyonEtUnBrouillon() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertSame('validee', DB::table('factures_achat')->where('id', $monde['brouillon']->id)->value('statut'))
7. $this->assertSame(self::ANCIENNE, self::identiteFigee($monde['brouillon']->id))
8. $this->assertSame(self::NOUVELLE, self::fiche($ficheId))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_validation_attend_la_modification_de_l_espace_de_la_societe_et_fige_la_nouvelle_identite`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVELLE`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($lyon1Id))` ; `app(ValiderFactureAchatAction::class)` ; `->handle(User::query()->findOrFail($valideurId), FactureAchat::query()->findOrFail($brouillonId))` ; `app(GererLesFournisseursDeLaSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteDuFournisseurFigeeConcurrenceTest::lyonEtUnBrouillon() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertSame('validee', DB::table('factures_achat')->where('id', $brouillonId)->value('statut'))
7. $this->assertSame(self::NOUVELLE, self::identiteFigee($brouillonId))
8. $this->assertSame(self::NOUVELLE, self::fiche($monde['fiche']->id))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
