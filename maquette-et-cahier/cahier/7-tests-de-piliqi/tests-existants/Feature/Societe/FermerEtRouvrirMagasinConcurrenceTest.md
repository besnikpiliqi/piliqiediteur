# `tests/Feature/Societe/FermerEtRouvrirMagasinConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (7)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 71 ; sorts : adapter 7

## `test_une_vente_simultanee_a_la_fermeture_est_faite_avant_ou_refusee_apres`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertSame(! $laVenteDAbord, $resultat->failed(), $resultat->errorOutput())
6. $this->assertSame(StatutMagasin::Ferme, $magasin->fresh()->statut)
7. $this->assertSame([1, '12.00'], [ClotureCaisse::query()->sole()->nombre_ventes, ClotureCaisse::query()->sole()->total_ttc])
8. $this->assertNotNull(Facture::query()->sole()->cloture_caisse_id)
9. $this->assertStringContainsString('Ce magasin est fermé : seules la consultation et les téléchargements restent possibles.', $resultat->errorOutput())
10. $this->assertSame(0, Facture::query()->count())
11. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_creation_d_achat_qui_attendait_la_fermeture_est_refusee`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAchatAction::class)` ; `->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), Fournisseur::query()->findOrFail($fournisseurId), [ …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed())
6. $this->assertStringContainsString('Ce magasin est fermé : seules la consultation et les téléchargements restent possibles.', $resultat->errorOutput())
7. $this->assertSame(0, FactureAchat::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reouverture_qui_attendait_la_cession_d_un_magasin_ferme_est_refusee`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RouvrirMagasinAction::class)` ; `->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), $magasin, 'password')` ; `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $magasin->fresh(), MotifFermeture::Cession, 'password', 'Ma Boutique')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed())
6. $this->assertStringContainsString(RouvrirMagasinAction::MESSAGE_CEDE, $resultat->errorOutput())
7. $this->assertSame([StatutMagasin::Ferme, MotifFermeture::Cession, 1], [$cede->statut, $cede->motif_fermeture, PeriodeActivite::query()->where('magasin_id', $magasin->id)->count()])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reouverture_avant_la_validation_simultanee_a_la_saisie_du_code_met_le_magasin_en_activite`

- **Ligne** : 182
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->creerLeMagasinDuSiege($societe, 'Boutique', substr(FauxRepertoireSirene::siretDeLaBoutique($societe->siren), 9))` ; `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $boutique, MotifFermeture::Temporaire, self::MOT_DE_PASSE_CHOISI)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle($siren, $code, $email, self::MOT_DE_PASSE_CHOISI, '', '127.0.0.1')` ; `app(RouvrirMagasinAction::class)` ; `->handle($proprietaire, $boutique->fresh(), self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ FermerEtRouvrirMagasinConcurrenceTest::concurrencerDesQueLaSocieteEstLue() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertTrue($societe->fresh()->estValidee())
7. $this->assertSame(1, PeriodeActivite::query()->where('magasin_id', $boutique->id)->count())
8. $this->assertSame([(string) $boutique->siret], SiretMagasin::query()->where('magasin_id', $boutique->id)->whereNull('retire_le')->pluck('siret')->all())
9. $this->assertTrue($boutique->fresh()->peutVendre())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_validation_d_achat_qui_attendait_la_cession_est_refusee`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle($proprietaire, Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => '2.00', 'taux_tva' …` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(ValiderFactureAchatAction::class)` ; `->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), FactureAchat::query()->findOrFail($factureAchatId))` ; `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $magasin, MotifFermeture::Cession, 'password', 'Ma Boutique')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed())
6. $this->assertStringContainsString('Ce magasin est fermé : seules la consultation et les téléchargements restent possibles.', $resultat->errorOutput())
7. $this->assertSame([0, StatutFactureAchat::Brouillon], [$produit->fresh()->stock_quantite, $factureAchat->fresh()->statut])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_d_achat_valide_qui_attendait_la_cession_est_refusee`

- **Ligne** : 246
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle($proprietaire, app(CreerFactureAchatAction::class)->handle($proprietaire, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'p…` ; `app(CreerFactureAchatAction::class)` ; `->handle($proprietaire, $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => '2.00', 'taux_tva' => 20], ], ['date_fa…` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(ModifierFactureAchatAction::class)` ; `->handle( User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), FactureAchat::query()->findOrFail($factureAchatId),…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed())
6. $this->assertStringContainsString('Ce magasin est fermé : seules la consultation et les téléchargements restent possibles.', $resultat->errorOutput())
7. $this->assertSame([0, [5]], [$produit->fresh()->stock_quantite, $factureAchat->fresh()->lignes->pluck('quantite')->all()])
8. $this->assertSame([[TypeMouvementStock::InventaireOuverture, 10], [TypeMouvementStock::ReceptionAchat, 5], [TypeMouvementStock::SortieCession, 15]], MouvementStock::query()->where('produit_id', $produit->id)->orderBy('id')->get()->map(fn (MouvementStock $mouvement): array => [$mouvement->type, $mouvement->quantite])->all(),)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_choix_d_etablissement_principal_qui_attendait_la_cession_est_refuse`

- **Ligne** : 291
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_ouvert_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChoisirEtablissementPrincipalAction::class)` ; `->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), $magasin, true)` ; `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $magasin, MotifFermeture::Cession, 'password', 'Ma Boutique')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed())
6. $this->assertStringContainsString(ChoisirEtablissementPrincipalAction::MESSAGE_CEDE, $resultat->errorOutput())
7. $this->assertSame([true, false], [$magasin->fresh()->aEteCede(), $magasin->fresh()->est_etablissement_principal])
8. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::EtablissementPrincipalChoisi))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
