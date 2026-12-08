# `tests/Feature/Tenancy/VerificationDeLIsolationTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (27), tests généraux (23)
- **Objet** : Isolation par la base, les modèles et la vérification de nuit.
- **Tests** : 50 ; **assertions** (développées dans les aides) : 338 ; sorts : adapter 37, garder 13

## `test_deux_societes_justes_ne_donnent_aucun_probleme_et_le_code_0`

- **Ligne** : 74
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('app:verifier-isolation')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame(0, $code, $sortie)
4. $this->assertStringContainsString('Isolation vérifiée : aucun problème', $sortie)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_n_ecrit_rien_et_ne_montre_aucune_donnee_personnelle`

- **Ligne** : 85
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_e_mail_a_l_editeur_sans_donnee_d_une_societe`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table paiements disable trigger paiements_ajout_seul_update')` ; `Artisan::call('app:verifier-isolation')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['alter table paiements disable trigger paiements_ajout_seul_update'], $ecritures)
4. $this->assertStringContainsString('un déclencheur désactivé', $sortie)
5. $this->assertStringNotContainsString($donneePersonnelle, $sortie)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_declencheur_retire_ou_desactive_est_signale_par_la_base`

- **Ligne** : 107
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('drop trigger mouvements_stock_justifies on mouvements_stock')` ; `DB::statement('alter table factures disable trigger garde_vente_factures')` ; `(new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertContains(['SQL', 'mouvements_stock', 'mouvements_stock_justifies', 'aucun déclencheur'], $problemes)
2. $this->assertContains(['SQL', 'factures', 'garde_vente_factures', 'un déclencheur désactivé'], $problemes)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_garde_qui_refuse_d_effacer_un_fournisseur_retiree_est_signalee_par_la_base`

- **Ligne** : 125
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('drop trigger fournisseurs_sans_suppression_delete on fournisseurs')` ; `DB::statement('drop trigger fournisseurs_sans_suppression_truncate on fournisseurs')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], array_values(array_filter($this->problemesDe($controles->declencheurs()->problemes()), $deLaTableDesFournisseurs)))
2. $this->assertSame([['SQL', 'fournisseurs', 'fournisseurs_sans_suppression_delete', 'aucun déclencheur'], ['SQL', 'fournisseurs', 'fournisseurs_sans_suppression_truncate', 'aucun déclencheur'],], array_values(array_filter($this->problemesDe($controles->declencheurs()->problemes()), $deLaTableDesFournisseurs)))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_declencheurs_qui_figent_la_naissance_d_un_fournisseur_retires_ou_desactives_sont_signales_par_la_base`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('drop trigger fournisseurs_cree_par_figee on fournisseurs')` ; `DB::statement('drop trigger fournisseurs_cree_par_nom_figee on fournisseurs')` ; `DB::statement('alter table fournisseurs disable trigger fournisseurs_cree_dans_magasin_id_figee')` ; `DB::statement('drop trigger fournisseurs_created_at_figee on fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], array_values(array_filter($this->problemesDe($controles->declencheurs()->problemes()), $deLaTableDesFournisseurs)))
2. $this->assertSame([['SQL', 'fournisseurs', 'fournisseurs_created_at_figee', 'aucun déclencheur'], ['SQL', 'fournisseurs', 'fournisseurs_cree_dans_magasin_id_figee', 'un déclencheur désactivé'], ['SQL', 'fournisseurs', 'fournisseurs_cree_par_figee', 'aucun déclencheur'], ['SQL', 'fournisseurs', 'fournisseurs_cree_par_nom_figee', 'aucun déclencheur'],], $problemes)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fonction_de_garde_sans_chemin_de_recherche_fixe_est_signalee`

- **Ligne** : 170
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Entrée à créer** : `tests/Feature/Tenancy/VerificationDeLIsolationTest` · `test_une_fonction_de_garde_sans_chemin_de_recherche_fixe_est_signalee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter function garde_vente_factures() reset search_path')` ; `(new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertContains(['SQL', 'factures', 'garde_vente_factures', 'aucun search_path fixé'], $problemes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cle_simple_entre_deux_tables_d_un_magasin_est_signalee`

- **Ligne** : 179
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table lignes_facture drop constraint lignes_facture_magasin_id_facture_id_foreign')` ; `DB::statement('alter table lignes_facture add constraint lignes_facture_facture_simple foreign key (facture_id) references factures (id)')` ; `(new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertContains(['SQL', 'lignes_facture', 'lignes_facture_facture_simple', '(facture_id) vers factures (id)'], $problemes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_table_sans_regle_d_isolation_est_signalee`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('create table essai_sans_regle (id bigint primary key, magasin_id bigint)')` ; `(new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertContains(['SQL', 'essai_sans_regle', '—', 'aucune règle'], $problemes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_vers_une_ligne_d_une_autre_societe_est_signalee_par_la_base`

- **Ligne** : 198
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('traces_audit')` ; `(new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertContains(['SQL', 'traces_audit', 'entree_audit_id='.$entree.', societe_id='.$premier->societe_id, 'société n° '.$second->societe_id.' (ligne de journal_audit)'], $problemes)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_cite_d_une_autre_societe_est_signale_par_la_base`

- **Ligne** : 209
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::table('consultations_vies')` ; `(new ControlesDeLaBase(DB::connection(), new SchemaDeLaBase(DB::connection())))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertContains(['SQL', 'consultations_vies', (string) DB::table('consultations_vies')->max('id'), 'un compte de la société n° '.$second->societe_id], $problemes)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_modele_d_une_table_d_un_magasin_sans_son_scope_est_signale_par_laravel`

- **Ligne** : 221
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ControlesDeLApplication(DB::connection(), app(TenantContext::class)))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['Laravel', 'clients', $sansScope::class, 'un modèle sans le scope de sa portée']], $problemes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_qui_verrait_les_clients_d_un_autre_magasin_est_une_fuite_signalee`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `(new ControlesDeLApplication(DB::connection(), $contexteFautif))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertNotSame([], $fuites)
4. $this->assertSame('Laravel et SQL', array_values($fuites)[0]->couche)
5. $this->assertStringContainsString('désaccord entre Laravel et la base', array_values($fuites)[0]->trouve)
6. $this->assertFalse($rapport->estJuste())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_ou_un_produit_archive_n_est_pas_du_a_un_compte_et_n_est_pas_un_probleme`

- **Ligne** : 258
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : fabriques : `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `(new ControlesDeLApplication(DB::connection(), app(TenantContext::class)))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->problemesDe($rapport->problemes()), 'Un client ou un produit archivé ne se lit plus : la base ne le donne pas à voir.')
4. $this->assertTrue($rapport->estJuste())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_d_une_autre_societe_dans_une_ligne_d_une_societe_est_signale_par_la_base`

- **Ligne** : 274
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table ecarts_sirene drop constraint ecarts_sirene_societe_id_magasin_id_foreign')` ; `DB::table('ecarts_sirene')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame([['SQL', 'ecarts_sirene', (string) $ecart, 'un magasin de la société n° '.$second->societe_id]], $problemes)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_au_nom_du_proprietaire_dans_un_magasin_est_signalee_par_la_base`

- **Ligne** : 285
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->controlesDeLaBase()->ventesEtEncaissements()->problemes())
4. $this->assertSame([['SQL', 'factures', (string) $ticket->id, 'un compte de rôle « proprietaire »']], $problemes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_maillon_du_registre_qui_ne_suit_pas_le_precedent_de_son_magasin_est_signale_par_la_base`

- **Ligne** : 297
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('enregistrements_fiscaux')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->controlesDeLaBase()->chaines()->problemes())
4. $this->assertSame([['SQL', 'enregistrements_fiscaux', (string) $dernier->id, 'aucun maillon précédent de ce magasin']], $problemes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_fiscal_qui_designe_un_document_d_une_autre_societe_est_signale_par_la_base`

- **Ligne** : 311
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('enregistrements_fiscaux')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->controlesDeLaBase()->referencesPolymorphes()->problemes())
4. $this->assertSame([['SQL', 'enregistrements_fiscaux', (string) $enregistrement, 'une ligne de la société n° '.$second->societe_id]], $problemes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_notification_qui_parle_d_une_autre_societe_est_signalee_par_la_base`

- **Ligne** : 325
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('notifications')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame([['SQL', 'notifications', $notification, 'la société n° '.$second->societe_id.' (ou un magasin d\'une autre société)']], $problemes)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_fournisseurs_partages_par_les_magasins_d_une_societe_ne_donnent_aucun_probleme`

- **Ligne** : 337
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('app:verifier-isolation')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame(0, $code, $sortie)
4. $this->assertStringContainsString('Isolation vérifiée : aucun problème', $sortie)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cle_simple_d_une_table_d_un_magasin_vers_une_fiche_de_sa_societe_est_signalee`

- **Ligne** : 348
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table produits drop constraint produits_societe_id_fournisseur_id_foreign')` ; `DB::statement('alter table produits add constraint produits_fournisseur_simple foreign key (fournisseur_id) references fournisseurs (id)')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertContains(['SQL', 'produits', 'produits_fournisseur_simple', '(fournisseur_id) vers fournisseurs (id)'], $problemes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_d_une_autre_societe_dans_un_achat_est_signale_par_la_base`

- **Ligne** : 358
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::query()->where('nom', 'Grossiste partagé')->firstOrFail(), [['produit_id' => $produit->id, 'quantite' => 2, 'pr…` ; `DB::statement('alter table factures_achat drop constraint factures_achat_societe_id_fournisseur_id_foreign')` ; `DB::table('factures_achat')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes())
4. $this->assertSame([['SQL', 'factures_achat', (string) $achat->id, 'société n° '.$second->societe_id.' (ligne de fournisseurs)']], $problemes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_d_ecriture_d_une_autre_societe_dans_une_fiche_de_fournisseur_est_signale_par_la_base`

- **Ligne** : 376
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table fournisseurs drop constraint fournisseurs_societe_id_modifie_dans_magasin_id_foreign')` ; `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->controlesDeLaBase()->magasinsDansLeurSociete()->problemes())
4. $this->assertSame([['SQL', 'fournisseurs', (string) $partage->id, 'un magasin de la société n° '.$second->societe_id]], $problemes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_dont_la_societe_n_est_pas_celle_de_son_magasin_n_est_signale_qu_une_fois`

- **Ligne** : 393
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::statement('alter table produits drop constraint produits_societe_id_magasin_id_foreign')` ; `DB::statement('alter table produits drop constraint if exists produits_societe_id_fournisseur_id_foreign')` ; `DB::table('produits')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->controlesDeLaBase()->magasinsDansLeurSociete()->problemes())
4. $this->assertSame([['SQL', 'produits', (string) $produit->id, 'un magasin de la société n° '.$premier->societe_id]], $problemes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_cite_comme_auteur_d_un_fournisseur_hors_du_magasin_de_son_ecriture_est_signale_par_la_base`

- **Ligne** : 413
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : aides : `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->controlesDeLaBase()->comptesCites()->problemes())
4. $this->assertSame([['SQL', 'fournisseurs', (string) $partage->id, 'un membre du magasin n° '.$premierBis->id]], $problemes)
5. $this->assertSame([], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_ecritures_d_un_administrateur_devenu_membre_d_un_autre_magasin_faites_avant_son_changement_de_role_ne_sont_pas_signalees`

- **Ligne** : 441
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`
- **Données de départ** : aides : `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:05:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)` ; `Artisan::call('app:verifier-isolation')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$administrateur->id, $premier->id], [(int) DB::table('fournisseurs')->where('id', $partage->id)->value('modifie_par'), (int) DB::table('fournisseurs')->where('id', $partage->id)->value('modifie_dans_magasin_id')])
4. $this->assertSame([$premier->id], array_map(intval(...), DB::table('journal_audit')->where('auteur_id', $administrateur->id)->where('action', 'fournisseur_modifie')->pluck('magasin_id')->all()))
5. $this->assertSame([$administrateur->id, $premier->id], [(int) DB::table('factures_achat')->where('id', $achat->id)->value('cree_par'), (int) DB::table('factures_achat')->where('id', $achat->id)->value('magasin_id')])
6. $this->assertSame([], $this->controlesDeLaBase()->comptesCites()->problemes())
7. $this->assertSame([$premierBis->id], array_map(intval(...), DB::table('affectations')->where('user_id', $administrateur->id)->whereNotNull('role')->pluck('magasin_id')->all()))
8. $this->assertSame([], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()))
9. $this->assertSame(0, Artisan::call('app:verifier-isolation'), Artisan::output())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ecriture_d_un_administrateur_devenu_membre_faite_apres_son_changement_de_role_hors_de_son_magasin_est_signalee`

- **Ligne** : 471
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`
- **Données de départ** : aides : `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:05:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)` ; `DB::table('fournisseurs')` ; `DB::table('factures_achat')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()))
4. $this->assertSame([$signale('fournisseurs', $partage->id)], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()))
5. $this->assertSame($attendus, $problemes)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_cite_comme_auteur_d_une_ligne_d_un_autre_magasin_est_signale_par_la_base`

- **Ligne** : 504
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : aides : `membre()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:05:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('factures_achat')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()))
4. $this->assertSame([['SQL', 'factures_achat', (string) $achat->id, 'un membre du magasin n° '.$premierBis->id]], $this->problemesDe($this->controlesDeLaBase()->comptesCites()->problemes()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_fournisseurs_ecrits_dans_l_espace_de_la_societe_ne_donnent_aucun_probleme`

- **Ligne** : 527
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($partage)` ; `Artisan::call('app:verifier-isolation')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertNull(DB::table('fournisseurs')->where('id', $partage->id)->value('modifie_dans_magasin_id'))
4. $this->assertSame([], $controles->fichesEcritesHorsDUnMagasin()->problemes())
5. $this->assertSame([], $controles->comptesCites()->problemes())
6. $this->assertSame([], $controles->magasinsDansLeurSociete()->problemes())
7. $this->assertSame([], $controles->clesComposees()->problemes())
8. $this->assertSame(0, Artisan::call('app:verifier-isolation'), Artisan::output())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_de_fournisseur_ecrite_hors_d_un_magasin_par_un_compte_qui_ne_les_gere_pas_est_signalee_par_la_base`

- **Ligne** : 553
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : aides : `membre()`, `administrateur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SANS_ENTREE`.
- **Geste** : `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->fichesHorsDUnMagasin())
4. $this->assertSame([['SQL', 'fournisseurs', (string) $partage->id, $trouve]], $this->fichesHorsDUnMagasin())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_auteur_permis_au_moment_de_l_ecriture_le_reste_et_un_compte_hors_de_la_societe_un_cabinet_ou_un_expert_comptable_est_signale`

- **Ligne** : 589
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : aides : `proprietaireDe()`, `administrateur()`, `ouvrirUnCabinet()`, `collaborateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierAdministrateurAction::class)` ; `app(ChangerLeRoleDeSocieteAction::class)` ; `app(ChangerStatutCompteAction::class)` ; `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([[false, $administrateur->id, null], [true, $administrateur->id, null]], [$this->archivageDe($partage), $this->archivageDe($creee)])
4. $this->assertNotNull($ligne) ⟵ VerificationDeLIsolationTest::archivageDe()
5. $this->assertNotNull($ligne) ⟵ VerificationDeLIsolationTest::archivageDe()
6. $this->assertSame([], $this->fichesHorsDUnMagasin())
7. $this->assertFalse(DB::table('autorisations_societe')->where('user_id', $administrateur->id)->exists())
8. $this->assertSame([], $this->fichesHorsDUnMagasin())
9. $this->assertSame([], $this->fichesHorsDUnMagasin())
10. $this->assertSame([], $this->fichesHorsDUnMagasin())
11. $this->assertSame(StatutCompte::Retire, $administrateur->refresh()->statut)
12. $this->assertSame([], $this->fichesHorsDUnMagasin())
13. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
14. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
15. $this->assertSame([['SQL', 'fournisseurs', (string) $partage->id, $trouve]], $this->fichesHorsDUnMagasin())
16. $this->assertSame([], $this->fichesHorsDUnMagasin())
17. $this->assertSame([['SQL', 'fournisseurs', $duCabinet, 'un compte d\'un cabinet d\'expertise comptable'], ['SQL', 'fournisseurs', $duCabinet, 'un compte d\'un cabinet d\'expertise comptable'],], $this->fichesHorsDUnMagasin())
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ecriture_hors_d_un_magasin_sans_son_entree_au_journal_d_audit_est_signalee_meme_au_nom_du_proprietaire`

- **Ligne** : 664
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`
- **Données de départ** : aides : `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 11:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 12:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SANS_ENTREE`.
- **Geste** : `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame($proprietaire->id, $this->archivageDe($partage)[1])
4. $this->assertNotNull($ligne) ⟵ VerificationDeLIsolationTest::archivageDe()
5. $this->assertSame(1, DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_dans_magasin_id' => null]))
6. $this->assertSame($sansEntree, $this->fichesHorsDUnMagasin())
7. $this->assertSame([], $this->fichesHorsDUnMagasin())
8. $this->assertSame(1, DB::table('fournisseurs')->where('id', $partage->id)->update(['modifie_par' => $proprietaire->id]))
9. $this->assertSame($sansEntree, $this->fichesHorsDUnMagasin())
10. $this->assertSame([[false, $proprietaire->id, null]], [$this->archivageDe($partage)])
11. $this->assertNotNull($ligne) ⟵ VerificationDeLIsolationTest::archivageDe()
12. $this->assertSame([], $this->fichesHorsDUnMagasin())
13. $this->assertSame([['fournisseurs', (string) $partage->id, 'cree_par', self::SANS_ENTREE, ReglesDIsolation::REGLE_JOURNAL_DES_FICHES]], array_map(static fn (ProblemeDIsolation $probleme): array => [$probleme->table, $probleme->identifiant, $probleme->colonne, $probleme->trouve, $probleme->regle], $this->controlesDeLaBase()->fichesEcritesHorsDUnMagasin()->problemes()),)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ecriture_dont_l_entree_a_pu_expirer_n_est_pas_signalee_et_une_ecriture_posterieure_l_est`

- **Ligne** : 707
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 11:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SANS_ENTREE`.
- **Geste** : `app(TenantContext::class)` ; `DB::table('journal_audit')` ; `$this->artisan('app:purger-journal-audit')` ; `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($sequence)
3. ->assertSuccessful()
4. $this->assertFalse($entreeDeLAncienne()->exists())
5. $this->assertSame([], $this->fichesHorsDUnMagasin())
6. $this->assertSame([], $this->fichesHorsDUnMagasin())
7. $this->assertSame([['SQL', 'fournisseurs', (string) $ancienne->id, self::SANS_ENTREE]], $this->fichesHorsDUnMagasin())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_archivage_ou_une_restauration_sans_les_evenements_de_la_fiche_est_signale`

- **Ligne** : 746
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_chaque_defaut_plante_est_trouve_et_nomme`
- **Entrée à créer** : `tests/Feature/Tenancy/VerificationDeLIsolationTest` · `test_un_archivage_ou_une_restauration_sans_les_evenements_de_la_fiche_est_signale` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:05:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SANS_ENTREE`.
- **Geste** : `app(TenantContext::class)` ; `app(GererLesFournisseursDeLaSocieteAction::class)` ; `$this->archiverLeFournisseurDeLaSociete($fiche)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->fichesHorsDUnMagasin())
3. $this->assertSame([true, $proprietaire->id, null], $this->archivageDe($fiche))
4. $this->assertNotNull($ligne) ⟵ VerificationDeLIsolationTest::archivageDe()
5. $this->assertSame($sansEntree, $this->fichesHorsDUnMagasin())
6. $this->assertSame([], $this->fichesHorsDUnMagasin())
7. $this->assertSame([true, $proprietaire->id, null], $this->archivageDe($fiche))
8. $this->assertNotNull($ligne) ⟵ VerificationDeLIsolationTest::archivageDe()
9. $this->assertSame([], $this->fichesHorsDUnMagasin())
10. $this->assertSame([false, $proprietaire->id, null], $this->archivageDe($fiche))
11. $this->assertNotNull($ligne) ⟵ VerificationDeLIsolationTest::archivageDe()
12. $this->assertSame($sansEntree, $this->fichesHorsDUnMagasin())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_qui_verrait_les_fournisseurs_d_une_autre_societe_est_une_fuite_signalee`

- **Ligne** : 776
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ControlesDeLApplication(DB::connection(), $contexteFautif))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertNotSame([], $fuites)
4. $this->assertSame('Laravel et SQL', array_values($fuites)[0]->couche)
5. $this->assertStringContainsString('désaccord entre Laravel et la base', array_values($fuites)[0]->trouve)
6. $this->assertFalse($rapport->estJuste())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_fournisseurs_d_une_societe_se_lisent_dans_chacun_de_ses_magasins_sans_probleme`

- **Ligne** : 800
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ControlesDeLApplication(DB::connection(), app(TenantContext::class)))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietesAvecLeursFournisseurs() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->problemesDe($rapport->problemes()), 'Chaque magasin lit les fournisseurs de sa société, archivés exclus, comme la base les donne.')
4. $this->assertTrue($rapport->estJuste())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cle_simple_d_une_fiche_de_societe_vers_le_magasin_de_son_ecriture_est_signalee`

- **Ligne** : 810
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table fournisseurs drop constraint fournisseurs_societe_id_modifie_dans_magasin_id_foreign')` ; `DB::statement('alter table fournisseurs add constraint fournisseurs_magasin_simple foreign key (modifie_dans_magasin_id) references magasins (id)')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertContains(['SQL', 'fournisseurs', 'fournisseurs_magasin_simple', '(modifie_dans_magasin_id) vers magasins (id)'], $problemes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_composee_declaree_privee_de_sa_cle_est_signalee_par_la_base`

- **Ligne** : 830
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement("alter table {$table} drop constraint {$cle}")`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $this->controlesDeLaBase()->clesComposees()->problemes())
2. $this->assertSame([['SQL', 'clients_confies', '—', 'societe_id, lien_id', '(societe_id, lien_id) vers liens_cabinet (cabinet_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_DE_SOCIETE], ['SQL', 'factures_achat', '—', 'societe_id, fournisseur_id', '(societe_id, fournisseur_id) vers fournisseurs (societe_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_DE_SOCIETE], ['SQL', 'fournisseurs', '—', 'societe_id, modifie_dans_magasin_id', '(societe_id, modifie_dans_magasin_id) vers magasins (societe_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_DE_SOCIETE], ['SQL', 'lignes_facture', '—', 'magasin_id, facture_id', '(magasin_id, facture_id) vers factures (magasin_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_COMPOSEES], ['SQL', 'preferences_tableau_de_bord', '—', 'societe_id, user_id', '(societe_id, user_id) vers users (societe_id, id)', 'aucune clé étrangère', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],], $problemes)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cle_en_trop_a_cote_de_la_cle_composee_d_une_reference_declaree_est_signalee_par_la_base`

- **Ligne** : 866
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new SchemaDeLaBase(DB::connection()))` ; `DB::statement('alter table lignes_facture add constraint lignes_facture_facture_en_trop foreign key (facture_id) references factures (id)')` ; `DB::statement('alter table fournisseurs add constraint fournisseurs_magasin_en_trop foreign key (modifie_dans_magasin_id) references magasins (id)')` ; `DB::statement('alter table preferences_tableau_de_bord add constraint preferences_tableau_de_bord_compte_en_trop foreign key (user_id) references use…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertContains('produits_magasin_id_foreign', $noms)
2. $this->assertContains('produits_societe_id_magasin_id_foreign', $noms)
3. $this->assertSame([], $this->controlesDeLaBase()->clesComposees()->problemes())
4. $this->assertSame([['SQL', 'fournisseurs', 'fournisseurs_magasin_en_trop', 'modifie_dans_magasin_id', '(societe_id, modifie_dans_magasin_id) vers magasins (societe_id, id)', '(modifie_dans_magasin_id) vers magasins (id)', ReglesDIsolation::REGLE_CLES_DE_SOCIETE], ['SQL', 'lignes_facture', 'lignes_facture_facture_en_trop', 'facture_id', '(magasin_id, facture_id) vers factures (magasin_id, id)', '(facture_id) vers factures (id)', ReglesDIsolation::REGLE_CLES_COMPOSEES], ['SQL', 'preferences_tableau_de_bord', 'preferences_tableau_de_bord_compte_en_trop', 'user_id', '(societe_id, user_id) vers users (societe_id, id)', '(user_id) vers users (id)', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],], $problemes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_composee_declaree_dont_la_colonne_manque_au_schema_est_signalee_sans_arreter_la_verification`

- **Ligne** : 895
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table preferences_tableau_de_bord drop column user_id')` ; `Artisan::call('app:verifier-isolation')` ; `app(VerificationDeLIsolation::class)`.
- **Ce qui change** :
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame(1, $code, $sortie)
4. $this->assertStringContainsString('Isolation : 1 problème(s).', $sortie)
5. $this->assertSame([['SQL', 'Clés composées', 'preferences_tableau_de_bord', '—', 'societe_id, user_id', '(societe_id, user_id) vers users (societe_id, id)', 'une colonne absente du schéma', ReglesDIsolation::REGLE_CLES_DE_SOCIETE],], $problemes)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_references_composees_est_exactement_celle_des_cles_composees_du_schema`

- **Ligne** : 921
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame($declarees, $composees)
2. $this->assertSame([], $autres)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_d_un_magasin_privee_de_sa_cle_composee_qui_vise_le_ticket_d_une_autre_societe_est_signalee_par_la_base`

- **Ligne** : 960
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table lignes_facture drop constraint lignes_facture_magasin_id_facture_id_foreign')` ; `DB::table('lignes_facture')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes())
4. $this->assertSame([['SQL', 'lignes_facture', (string) $ligne, 'société n° '.$second->societe_id.', magasin n° '.$second->id.' (ligne de factures)']], $problemes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_d_un_magasin_privee_de_sa_cle_composee_qui_vise_le_ticket_d_un_autre_magasin_de_sa_societe_est_signalee_par_la_base`

- **Ligne** : 982
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::statement('alter table lignes_facture drop constraint lignes_facture_magasin_id_facture_id_foreign')` ; `DB::table('lignes_facture')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes())
3. $this->assertSame([['SQL', 'lignes_facture', (string) $ligne, 'magasin_id, facture_id', 'société n° '.$premier->societe_id.', magasin n° '.$premier->id, 'société n° '.$premier->societe_id.', magasin n° '.$premierBis->id.' (ligne de factures)', ReglesDIsolation::REGLE_MAGASINS],], $problemes)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_confie_prive_de_sa_cle_composee_qui_vise_le_lien_d_un_autre_cabinet_est_signale_par_la_base`

- **Ligne** : 1009
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : aides : `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('SET CONSTRAINTS ALL IMMEDIATE')` ; `DB::statement('alter table clients_confies drop constraint clients_confies_societe_id_lien_id_foreign')` ; `DB::table('clients_confies')`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
7. $this->assertNotSame($collaborateur->societe_id, $autreCollaborateur->societe_id)
8. $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes())
9. $this->assertSame([['SQL', 'clients_confies', (string) $confie, 'societe_id, lien_id', 'société n° '.$collaborateur->societe_id, 'société n° '.$autreCollaborateur->societe_id.' (ligne de liens_cabinet)', ReglesDIsolation::REGLE_SOCIETES],], $problemes)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_d_une_autre_societe_dans_une_ligne_d_une_societe_privee_de_sa_cle_n_est_signale_qu_une_fois`

- **Ligne** : 1036
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table ecarts_sirene drop constraint ecarts_sirene_societe_id_magasin_id_foreign')` ; `DB::table('ecarts_sirene')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame([['SQL', 'ecarts_sirene', (string) $ecart, 'un magasin de la société n° '.$second->societe_id]], $this->problemesDe($controles->magasinsDansLeurSociete()->problemes()))
4. $this->assertSame([], $controles->referencesEntreLignes()->problemes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_leurs_cles_composees_les_clients_confies_justes_ne_sont_pas_signales_et_un_compte_hors_de_la_societe_l_est`

- **Ligne** : 1058
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`
- **Données de départ** : aides : `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('SET CONSTRAINTS ALL IMMEDIATE')` ; `DB::statement("alter table {$table} drop constraint {$cle}")` ; `DB::table('preferences_tableau_de_bord')`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertTrue(DB::table('clients_confies')->where('user_id', $collaborateur->id)->exists())
6. $this->assertSame([], $this->controlesDeLaBase()->referencesEntreLignes()->problemes())
7. $this->assertSame([], $this->controlesDeLaBase()->comptesCites()->problemes())
8. $this->assertSame($attendus, $problemes)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_est_planifiee_chaque_nuit_a_4_h_40_heure_de_paris_sur_un_seul_serveur`

- **Ligne** : 1094
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_planifiee_chaque_nuit_en_production_et_en_developpement`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('schedule:list')` ; `app(Schedule::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. ->assertSuccessful()
2. $this->assertCount(1, $verification)
3. $this->assertSame('40 4 * * *', $verification[0]->expression)
4. $this->assertSame(Calendrier::deParis()->fuseau(), $verification[0]->timezone)
5. $this->assertTrue($verification[0]->onOneServer)
6. $this->assertTrue($verification[0]->withoutOverlapping)
7. $this->assertStringContainsString('--prevenir-l-editeur', (string) $verification[0]->command)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_nuit_juste_ne_previent_personne_et_retient_sa_reussite`

- **Ligne** : 1109
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_planifiee_chaque_nuit_en_production_et_en_developpement`
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-15 04:40:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame(0, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]))
4. Mail::assertNothingSent()
5. $this->assertSame(self::aParis('2026-11-15 04:40:00')->getTimestamp(), Cache::get(VerifierLIsolation::CLE_DE_LA_DERNIERE_REUSSITE))
6. Log::shouldHaveReceived('info')->withArgs(static fn (string $message): bool => (bool) preg_match('/^Vérification de l\'isolation : \d+ lignes vérifiées en \d+,\d s, 0 problème\(s\)\.$/u', $message))->once()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_probleme_previent_l_editeur_une_seule_fois_par_nuit_sans_aucune_donnee_personnelle`

- **Ligne** : 1124
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_e_mail_a_l_editeur_sans_donnee_d_une_societe`
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-15 04:40:00'))` ; `$this->travelTo(self::aParis('2026-11-16 04:40:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('create table essai_sans_regle (id bigint primary key)')` ; `Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame(1, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]))
4. $this->assertSame(1, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]))
5. Mail::assertSentCount(1)
6. Mail::assertSent(AlerteEditeurMail::class, function (AlerteEditeurMail $alerte) use ($premier): bool { $texte = implode("\n", $alerte->lignes); $proprietaire = $premier->societe->proprietaire()->firstOrFail(); foreach ([(string) $proprietaire->name, (string) $proprietaire->email, (string) $proprietaire->identifiantDeConnexion(), (string) $premier->nom, (string) $premier->societe->raison_sociale, (string) $premier->societe->siren] as $donneePersonnelle) { $this->assertStringNotContainsString($donneePersonnelle, $texte); } return $alerte->hasTo('alertes@editeur.test') && $alerte->objet === VerifierLIsolation::OBJET_DES_PROBLEMES && str_contains($texte, 'a trouvé 1 problème(s)') && str_contains($texte, 'Tables connues : 1 problème(s).') && str_contains($texte, 'table essai_sans_regle, ligne —, colonne — ; attendu : une règle d\'isolation ; trouvé : aucune règle.'); })
7. $this->assertStringNotContainsString($donneePersonnelle, $texte)
8. $this->assertNull(Cache::get(VerifierLIsolation::CLE_DE_LA_DERNIERE_REUSSITE))
9. Log::shouldHaveReceived('critical')->withArgs(static fn (string $message): bool => $message === 'Isolation : 1 problème(s). Tables connues : 1 problème(s).')->twice()
10. $this->assertSame(1, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]))
11. Mail::assertSentCount(2)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_verification_qui_ne_finit_pas_previent_l_editeur`

- **Ligne** : 1159
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_e_mail_a_l_editeur_sans_donnee_d_une_societe`
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-15 04:40:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('alter table liens_cabinet rename to liens_cabinet_disparus')` ; `Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, Artisan::call('app:verifier-isolation', ['--prevenir-l-editeur' => true]))
2. Mail::assertSent(AlerteEditeurMail::class, static fn (AlerteEditeurMail $alerte): bool => $alerte->objet === 'Contrôle de l\'isolation non terminé' && str_contains(implode(' ', $alerte->lignes), 's\'est arrêtée avant la fin (QueryException) : l\'isolation des sociétés et des magasins n\'a pas été contrôlée cette nuit.'))
3. $this->assertSame(self::aParis('2026-11-14 04:41:00')->getTimestamp(), Cache::get(VerifierLIsolation::CLE_DE_LA_DERNIERE_REUSSITE))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_entiere_sort_avec_le_code_1_au_premier_probleme`

- **Ligne** : 1174
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/VerifierIsolationTest` · `test_base_saine_aucun_probleme`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('create table essai_sans_regle (id bigint primary key)')` ; `Artisan::call('app:verifier-isolation')` ; `app(VerificationDeLIsolation::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VerificationDeLIsolationTest::deuxSocietes() → TestCase::ouvrirUneSociete()
3. $this->assertSame(1, $code)
4. $this->assertStringContainsString('Isolation : 1 problème(s).', Artisan::output())
5. $this->assertFalse(app(VerificationDeLIsolation::class)->verifier()->estJuste())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
