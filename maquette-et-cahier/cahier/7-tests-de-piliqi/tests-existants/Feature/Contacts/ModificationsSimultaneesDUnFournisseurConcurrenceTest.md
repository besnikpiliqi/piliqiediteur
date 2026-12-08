# `tests/Feature/Contacts/ModificationsSimultaneesDUnFournisseurConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (5)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 44 ; sorts : adapter 5

## `test_une_correction_du_magasin_sur_le_meme_attribut_est_refusee_apres_celle_de_l_espace`

- **Ligne** : 69
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesFournisseursDeLaSocieteAction::class)` ; `->set(Magasin::query()->findOrFail($lyon2Id))` ; `app(ModifierUneFicheAction::class)` ; `->handle($responsable, $fiche, $lue, ['telephone' => '0300000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModificationsSimultaneesDUnFournisseurConcurrenceTest::lyonEtUneFicheLueParLesDeuxEcrans() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame('0200000000', DB::table('fournisseurs')->where('id', $ficheId)->value('telephone'))
6. $this->assertNull(DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_dans_magasin_id'))
7. $this->assertSame(1, DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $ficheId)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_de_l_espace_sur_le_meme_attribut_est_refusee_apres_celle_du_magasin`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierUneFicheAction::class)` ; `->handle($monde['responsable'], Fournisseur::query()->findOrFail($ficheId), $lue, ['telephone' => '0200000000'])` ; `app(GererLesFournisseursDeLaSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModificationsSimultaneesDUnFournisseurConcurrenceTest::lyonEtUneFicheLueParLesDeuxEcrans() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame('0200000000', DB::table('fournisseurs')->where('id', $ficheId)->value('telephone'))
6. $this->assertSame($lyon2Id, (int) DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_dans_magasin_id'))
7. $this->assertSame(1, DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $ficheId)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_corrections_d_attributs_differents_se_cumulent_sans_rien_perdre`

- **Ligne** : 167
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesFournisseursDeLaSocieteAction::class)` ; `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($lyon2Id))` ; `app(ModifierUneFicheAction::class)` ; `->handle($responsable, Fournisseur::query()->findOrFail($ficheId), $lue, ['email' => 'nouveau@grossiste.test'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModificationsSimultaneesDUnFournisseurConcurrenceTest::lyonEtUneFicheLueParLesDeuxEcrans() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame(['0200000000', 'nouveau@grossiste.test', $lyon2Id], [DB::table('fournisseurs')->where('id', $ficheId)->value('telephone'), DB::table('fournisseurs')->where('id', $ficheId)->value('email'), (int) DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_dans_magasin_id'),])
6. $this->assertSame(2, DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $ficheId)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_meme_valeur_envoyee_par_le_magasin_apres_l_espace_n_ecrit_rien`

- **Ligne** : 209
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesFournisseursDeLaSocieteAction::class)` ; `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($lyon2Id))` ; `app(ModifierUneFicheAction::class)` ; `->handle($responsable, Fournisseur::query()->findOrFail($ficheId), $lue, [...$lue, 'telephone' => '0200000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModificationsSimultaneesDUnFournisseurConcurrenceTest::lyonEtUneFicheLueParLesDeuxEcrans() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame($apresLEspace, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
6. $this->assertSame(['0200000000', $monde['proprietaire']->id, null], [DB::table('fournisseurs')->where('id', $ficheId)->value('telephone'), (int) DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_par'), DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_dans_magasin_id'),])
7. $this->assertSame(1, DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $ficheId)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_meme_valeur_envoyee_par_un_autre_magasin_n_ecrit_rien`

- **Ligne** : 251
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierUneFicheAction::class)` ; `->handle($responsableDeLyon1, Fournisseur::query()->findOrFail($ficheId), $lue, ['telephone' => '0200000000'])` ; `->set(Magasin::query()->findOrFail($lyon2Id))` ; `->handle($responsable, Fournisseur::query()->findOrFail($ficheId), $lue, [...$lue, 'telephone' => '0200000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ModificationsSimultaneesDUnFournisseurConcurrenceTest::lyonEtUneFicheLueParLesDeuxEcrans() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame($apresLyon1, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
6. $this->assertSame(['0200000000', $responsableDeLyon1->id, $lyon1->id], [DB::table('fournisseurs')->where('id', $ficheId)->value('telephone'), (int) DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_par'), (int) DB::table('fournisseurs')->where('id', $ficheId)->value('modifie_dans_magasin_id'),])
7. $this->assertSame(1, DB::table('journal_audit')->where('action', 'fournisseur_modifie')->where('cible_id', $ficheId)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
