# `tests/Feature/Fichiers/PdfDePiliqiTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (3)
- **Objet** : PDF des documents produits par PILIQI.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 16 ; sorts : garder 3

## `test_dompdf_n_execute_rien_et_ne_lit_que_ses_polices`

- **Ligne** : 34
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame([false, false, false], [$options['enable_javascript'], $options['enable_php'], $options['enable_remote']])
2. $this->assertSame([storage_path('fonts'), base_path('vendor/dompdf/dompdf/lib/fonts')], $options['chroot'])
3. $this->assertSame(['data://', 'file://'], array_keys($options['allowed_protocols']))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fichier_produit_part_avec_son_type_exact_sans_cache`

- **Ligne** : 50
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['Content-Type' => 'application/pdf', 'X-Content-Type-Options' => 'nosniff', 'Cache-Control' => 'private, no-store'], EnTetesDesFichiers::fichierProduit('application/pdf'),)
2. $this->assertSame(['Content-Type', 'Content-Disposition', 'X-Content-Type-Options', 'Content-Security-Policy', 'Cache-Control', 'Cross-Origin-Resource-Policy'], array_keys(EnTetesDesFichiers::fichierRecu('facture.pdf', 'application/pdf')),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_texte_dangereux_dans_un_document_reste_du_texte`

- **Ligne** : 71
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DevisPdfGenerator::class)` ; `app(AnalyseurDePdf::class)` ; `(new PieceDeposee('devis.pdf', $pdf))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertStringContainsString('<script>app.alert(1)</script>', $texte)
2. $this->assertStringContainsString('<link rel="stylesheet"', $texte)
3. $this->assertStringNotContainsString('/Subtype /Image', $pdf, 'Aucune image n\'est chargée.')
4. $this->assertStringNotContainsString('APP_KEY', $pdf)
5. $this->assertStringNotContainsString('cle-secrete-de-piliqi', $pdf)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
