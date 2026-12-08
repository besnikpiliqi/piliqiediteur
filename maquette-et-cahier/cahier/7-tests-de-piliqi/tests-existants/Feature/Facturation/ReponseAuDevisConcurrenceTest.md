# `tests/Feature/Facturation/ReponseAuDevisConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (2)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 20 ; sorts : adapter 2

## `test_deux_reponses_simultanees_par_le_meme_lien_n_en_enregistrent_qu_une`

- **Ligne** : 45
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerDocumentAction::class)` ; `->handle(self::responsableDeTest($magasin), $devis, 'client@exemple.fr', null, (string) Str::uuid())` ; `app(RepondreAuDevisEnLigneAction::class)` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail) use ($envoi, &$jeton): bool { $jeton = $mail->envoi->is($envoi) && preg_match('#/devis/([A-Za-z0-9]{64})"#', $mail->render(), $trouve) === 1 ? $trouve[1] : $jeton; return $jeton !== null; })
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->failed(), $resultat->output())
7. $this->assertStringContainsString(LienDuDevis::PLUS_VALABLE, $resultat->errorOutput())
8. $this->assertSame([ReponseAuDevis::Acceptation, 'Claire Martin'], [ReponseDuDevis::query()->sole()->reponse, ReponseDuDevis::query()->sole()->signataire])
9. $this->assertSame(StatutDevis::Accepte, $devis->fresh()->statut)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_transformations_simultanees_ne_creent_qu_une_facture`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $this->devisEnvoye($magasin))` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed(), $resultat->output())
6. $this->assertStringContainsString(CreerFactureDepuisDevisAction::REFUS_DEJA_TRANSFORME, $resultat->errorOutput())
7. $this->assertSame([1, StatutDevis::Converti], [Facture::query()->count(), $devis->fresh()->statut])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
