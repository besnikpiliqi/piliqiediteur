# `tests/Feature/Societe/JournalAuditTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (12)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 81 ; sorts : adapter 8, garder 4

## `test_la_base_refuse_de_modifier_ou_d_effacer_une_entree_non_expiree`

- **Ligne** : 39
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_societe_id_entree_audit_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('journal_audit')` ; `app(VerificateurJournalAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $entree->forceFill(['action' => ActionAuditee::MagasinCree])->save(), LogicException::class, 'Une entrée du journal d\'audit ne se modifie jamais.')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('journal_audit')->where('id', $entree->id)->update(['justification' => 'falsifié'])), QueryException::class, 'journal_audit : modification refusée')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('journal_audit')->where('id', $entree->id)->delete()), QueryException::class, 'journal_audit : suppression refusée avant expiration')
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('journal_audit')->truncate()), QueryException::class, 'journal_audit : ')
6. $this->assertSame([], app(VerificateurJournalAudit::class)->verifier($magasin->societe))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_entrees_sont_chainees_par_magasin_par_societe_et_par_categorie`

- **Ligne** : 58
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `inscrire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurJournalAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertGreaterThan(0, $avant)
3. $this->assertSame($suiteDe($entree), $entree->sequence)
4. $this->assertSame($secondeDeLyon->sequence, $premiereDeLyon->sequence + 1)
5. $this->assertSame(CategorieAudit::Verification, $verificationDeLyon->categorie)
6. $this->assertSame(JournalAudit::empreinte(JournalAudit::cle('tests'), $premiereDeLyon->empreinte, $secondeDeLyon), $secondeDeLyon->empreinte,)
7. $this->assertSame([$secondeDeLyon->sequence, $secondeDeLyon->empreinte], [$teteDeLyon->sequence, $teteDeLyon->empreinte])
8. $this->assertSame([], app(VerificateurJournalAudit::class)->verifier($societe))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_secret_ni_code_n_entre_jamais_au_journal`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_journal_du_cabinet_et_evenements_de_liaison`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->inscrire($magasin->societe, null, ActionAuditee::IdentiteModifiee, [$champ => 'valeur']), InvalidArgumentException::class, "Le champ « {$champ} » ne s'inscrit jamais au journal d'audit.",)
3. $this->assertThrows(fn () => $this->inscrire($magasin->societe, null, ActionAuditee::IdentiteModifiee, ['siren' => '100000009']), InvalidArgumentException::class, 'Le champ « siren » n\'est pas retenu par l\'action « identite_modifiee » du journal d\'audit.',)
4. $this->assertDoesNotMatchRegularExpression('/(^|_)'.preg_quote($interdit, '/').'(_|$)/', $champ, "{$action->value} retient {$champ}")
5. $this->assertSame($avant, $this->entrees($magasin->societe)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_echec_d_ecriture_du_journal_annule_l_action`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_echanges_des_interfaces_exterieures_dans_un_journal_a_part`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($this->proprietaireDe($magasin), $societe, ['raison_sociale' => 'Martin et Fils', 'capital_social' => '10000', 'immatriculation' => 'RCS Lyo…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($this->proprietaireDe($magasin), $societe, ['raison_sociale' => 'Martin et Fils', 'capital_social' => '10000', 'immatriculation' => 'RCS Lyon']), JournalAuditNonConfigureException::class,)
3. $this->assertSame($raisonSociale, $societe->fresh()->raison_sociale)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ip_et_le_navigateur_vont_dans_la_trace_separee`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_effacement_apres_expiration_delete`
- **Entrée à créer** : `tests/Feature/Societe/JournalAuditTest` · `test_l_ip_et_le_navigateur_vont_dans_la_trace_separee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()`, `inscrireParUneRequete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['203.0.113.7', 'Navigateur de test'], [$trace->ip, $trace->agent_utilisateur])
3. $this->assertStringNotContainsString('203.0.113.7', JournalAudit::contenuCanonique($entree))
4. $this->assertStringNotContainsString('Navigateur de test', JournalAudit::contenuCanonique($entree))
5. $this->assertNull(TraceAudit::withoutGlobalScopes()->find($parCommande->id))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_contenu_signe_ne_contient_d_adresse_ip_ni_de_navigateur`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_conservation_par_categorie`
- **Entrée à créer** : `tests/Feature/Societe/JournalAuditTest` · `test_aucun_contenu_signe_ne_contient_d_adresse_ip_ni_de_navigateur` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireParUneRequete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringNotContainsString('203.0.113.7', json_encode($ligne, JSON_UNESCAPED_UNICODE))
3. $this->assertStringNotContainsString('Navigateur de test', json_encode($ligne, JSON_UNESCAPED_UNICODE))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_effacement_des_entrees_expirees_garde_la_chaine_verifiable`

- **Ligne** : 182
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_effacement_apres_expiration_delete`
- **Données de départ** : fabriques : `Societe` ; aides : `inscrire()` ; horloge : `$this->travelTo(self::enUtc('2014-03-01 10:00:00'))` ; `$this->travelTo(self::enUtc('2016-01-01 10:00:00'))` ; `$this->travelTo(self::enUtc('2025-01-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:purger-journal-audit')` ; `app(VerificateurJournalAudit::class)` ; `$this->artisan('app:verifier-journal-audit', ['societe' => $societe->uuid])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. ->expectsOutput('2 entrée(s) du journal d\'audit effacée(s).')
2. ->assertSuccessful()
3. $this->assertSame([$recente->id], $this->entrees($societe)->pluck('id')->all())
4. $this->assertSame([$anciennes[1]->sequence, $anciennes[1]->empreinte], [$tete->reprise_sequence, $tete->reprise_empreinte])
5. $this->assertSame([], app(VerificateurJournalAudit::class)->verifier($societe))
6. ->assertSuccessful()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_entrees_de_la_gestion_des_acces_s_effacent_apres_cinq_ans`

- **Ligne** : 209
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Audit/JournalDAuditTest` · `test_conservation_par_categorie`
- **Données de départ** : fabriques : `Societe` ; aides : `inscrire()` ; horloge : `$this->travelTo(self::enUtc('2020-03-01 10:00:00'))` ; `$this->travelTo(self::enUtc('2021-03-01 10:00:00'))` ; `$this->travelTo(self::enUtc('2025-03-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:purger-journal-audit')` ; `app(VerificateurJournalAudit::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. ->expectsOutput('1 entrée(s) du journal d\'audit effacée(s).')
2. ->assertSuccessful()
3. $this->assertSame([CategorieAudit::Acces, CategorieAudit::Operations], [$acces->categorie, $operation->categorie])
4. $this->assertEqualsCanonicalizing([$operation->id, $accesRecent->id], $this->entrees($societe)->pluck('id')->all())
5. $this->assertSame([], app(VerificateurJournalAudit::class)->verifier($societe))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_suppression_des_dernieres_entrees_est_detectee`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ReglesDeLaBase/TeteJournalAuditTest` · `test_tetes_journal_audit_sans_suppression_delete`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLeDeclencheur('journal_audit', 'journal_audit_effacement_apres_expiration_delete')` ; `DB::table('journal_audit')` ; `app(VerificateurJournalAudit::class)` ; `$this->artisan('app:verifier-journal-audit', ['societe' => (string) $societe->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(["Chaîne de la société (operations) : la tête retient la séquence {$derniere->sequence}, la chaîne s'arrête à ".($derniere->sequence - 1).' ; des dernières entrées manquent ou ont été ajoutées hors du journal.'], $anomalies)
3. ->expectsOutput("Société n° {$societe->id} : {$anomalies[0]}")
4. ->assertFailed()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_inconnue_ou_un_texte_qui_n_est_ni_un_identifiant_ni_un_uuid_est_refuse`

- **Ligne** : 255
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ChaineDuJournalTest` · `test_empreinte_avec_la_cle_de_production_et_son_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:verifier-journal-audit', ['societe' => $designation])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->expectsOutput("Aucune société « {$designation} ».")
3. ->assertFailed()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_rotation_de_la_cle_garde_les_anciennes_entrees_verifiables`

- **Ligne** : 272
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ChaineDuJournalTest` · `test_empreinte_avec_la_cle_de_production_et_son_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurJournalAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['tests', 'tests-2'], [$ancienne->cle_id, $nouvelle->cle_id])
3. $this->assertSame([], app(VerificateurJournalAudit::class)->verifier($societe))
4. $this->assertContains("Chaîne de la société (operations) : séquence {$ancienne->sequence} chaînée par une clé inconnue (tests).", app(VerificateurJournalAudit::class)->verifier($societe))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_traces_de_plus_d_un_an_sont_effacees_sans_toucher_aux_entrees`

- **Ligne** : 292
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_effacement_apres_expiration_delete`
- **Données de départ** : fabriques : `Societe` ; aides : `inscrireParUneRequete()` ; horloge : `$this->travelTo(self::aParis('2024-03-01 10:00:00'))` ; `$this->travelTo(self::aParis('2024-06-01 10:00:00'))` ; `$this->travelTo(self::aParis('2025-03-02 04:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:purger-traces')` ; `app(VerificateurJournalAudit::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. ->expectsOutput('1 trace(s) technique(s) effacée(s).')
2. ->assertSuccessful()
3. $this->assertSame([$recente->id], TraceAudit::withoutGlobalScopes()->pluck('entree_audit_id')->all())
4. $this->assertSame([$ancienne->id, $recente->id], $this->entrees($societe)->pluck('id')->all())
5. $this->assertSame([], app(VerificateurJournalAudit::class)->verifier($societe))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
