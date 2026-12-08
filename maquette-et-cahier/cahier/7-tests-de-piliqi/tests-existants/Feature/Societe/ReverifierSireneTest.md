# `tests/Feature/Societe/ReverifierSireneTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (6)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 46 ; sorts : adapter 5, garder 1

## `test_la_reverification_mensuelle_ne_rend_pas_a_une_societe_validee_ce_qu_elle_a_vide`

- **Ligne** : 39
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ControleAuRepertoireTest` · `test_reverification_qui_change_de_territoire_alerte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($this->proprietaireDe($magasin), $societe, ['numero_tva' => '', 'raison_sociale' => '', 'capital_social' => '1000'])` ; `$this->artisan('app:reverifier-sirene', ['--toutes' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([null, null], [$societe->fresh()->numero_tva, $societe->fresh()->raison_sociale])
4. $this->assertSame(['verification_enregistree', 'verification_enregistree'], $this->entrees($societe)->slice($dejaInscrites)->map(fn (EntreeAudit $entree): string => $entree->action->value)->values()->all(),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reprise_demandee_par_le_proprietaire_connecte_s_inscrit_au_nom_du_systeme`

- **Ligne** : 62
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ControleAuRepertoireTest` · `test_reverification_qui_change_de_territoire_alerte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `app(RepertoireSirene::class)` ; `app(TenantContext::class)` ; `app(ReverificationSirene::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($magasin->fresh()->etablissement_verifie_le)
3. $this->assertSame(['verification_enregistree', 'systeme', null], [$entree->action->value, $entree->origine, $entree->auteur_id])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_ou_une_categorie_differente_se_signale_au_proprietaire_et_a_l_editeur`

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ControleAuRepertoireTest` · `test_reverification_qui_change_de_territoire_alerte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(RepertoireSirene::class)` ; `$this->artisan('app:reverifier-sirene', ['--toutes' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertNotNull($magasin->fresh()->etablissement_verifie_le)
4. $this->assertSame([true, false], [$societe->fresh()->estValidee(), $societe->fresh()->estClose()])
5. $this->assertCount(2, $avis)
6. $this->assertStringContainsString('Catégorie juridique lue avant : 5499 ; lue aujourd\'hui : 5710.', $avis->implode("\n"))
7. $this->assertStringContainsString("Ma Boutique (SIRET {$magasin->siret}) : L'adresse du magasin n'est plus celle que le répertoire donne de son établissement : 1 RUE DE LA REPUBLIQUE, 69001 LYON.", $avis->implode("\n"))
8. Mail::assertSent(AlerteEditeurMail::class, 2)
9. Mail::assertSent(AlerteEditeurMail::class, fn (AlerteEditeurMail $mail): bool => $mail->objet === 'Revérification Sirene : écart sur une société validée' && str_contains(implode("\n", $mail->lignes), '69001 LYON'))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_categorie_juridique_suit_le_repertoire_sans_changer_la_forme_d_une_societe_validee`

- **Ligne** : 113
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ControleAuRepertoireTest` · `test_code_d_activite_garde_tel_que_le_repertoire_le_donne`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->artisan('app:reverifier-sirene', ['--toutes' => true])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame(['5710', FormeJuridique::Sarl], [$societe->fresh()->categorie_juridique_insee, $societe->fresh()->forme_juridique])
4. $this->assertSame([['categorie_juridique_insee' => '5499'], ['categorie_juridique_insee' => '5710'], 'systeme'], [$entree->anciennes_valeurs, $entree->nouvelles_valeurs, $entree->origine])
5. Log::shouldHaveReceived('warning')->with('Revérification Sirene : catégorie juridique différente pour une société validée.', ['societe_id' => $societe->id, 'avant' => '5499', 'apres' => '5710'])->once()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_controle_repris_ne_vaut_pas_pour_un_siret_corrige_pendant_la_consultation`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ControleAuRepertoireTest` · `test_reverification_qui_change_de_territoire_alerte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `app(ModifierEtablissementAction::class)` ; `->handle($proprietaire, $magasin->fresh(), ['nic' => substr($nouveauSiret, 9)])` ; `app(TenantContext::class)` ; `$this->artisan('app:reverifier-sirene')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([$nouveauSiret, null], [$magasin->fresh()->siret, $magasin->fresh()->etablissement_verifie_le])
4. $this->assertSame([['indisponible', $ancienSiret], ['indisponible', $nouveauSiret]], $this->controlesDeLEtablissement($magasin))
5. ->assertSuccessful()
6. $this->assertNull($magasin->fresh()->etablissement_verifie_le)
7. $this->assertSame([['indisponible', $ancienSiret], ['indisponible', $nouveauSiret], ['negative', $nouveauSiret]], $this->controlesDeLEtablissement($magasin))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_demenagement_pendant_la_reverification_mensuelle_ne_signale_aucun_ecart`

- **Ligne** : 169
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ControleAuRepertoireTest` · `test_reverification_qui_change_de_territoire_alerte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerSiretAction::class)` ; `->handle($proprietaire, $magasin->fresh(), substr($nouveauSiret, 9), 'password')` ; `app(RepertoireSirene::class)` ; `app(TenantContext::class)` ; `$this->artisan('app:reverifier-sirene', ['--toutes' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame($nouveauSiret, $magasin->fresh()->siret)
4. $this->assertSame([['concluante', $ancienSiret], ['concluante', $nouveauSiret]], $this->controlesDeLEtablissement($magasin))
5. $this->assertSame([], $proprietaire->notifications()->get()->filter(fn ($notification): bool => $notification->data['title'] === 'Écart au répertoire Sirene')->all())
6. Mail::assertNotSent(AlerteEditeurMail::class)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
