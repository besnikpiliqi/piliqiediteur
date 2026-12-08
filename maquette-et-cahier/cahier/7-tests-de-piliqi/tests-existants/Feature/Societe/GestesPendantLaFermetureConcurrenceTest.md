# `tests/Feature/Societe/GestesPendantLaFermetureConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 134 ; sorts : adapter 3

## `test_un_geste_simultane_a_la_fermeture_du_magasin_passe_avant_elle_ou_est_refuse_apres`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_etablissement_deja_ferme`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `preparer()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `MAGASIN_FERME`, `GESTES`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->verifier($geste, $leGesteDAbord, $parametres)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (47) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser() → TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser() → TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser() → TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser() → TestCase::attendreLeProcessusConcurrent()
7. $this->assertSame(StatutMagasin::Ferme, $magasin->fresh()->statut)
8. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
9. $this->assertTrue($resultat->failed(), $resultat->output())
10. $this->assertStringContainsString(self::MAGASIN_FERME, $resultat->errorOutput())
11. $this->assertSame($fait ? 1 : 0, FactureAchat::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
12. $this->assertSame($fait ? 0 : 1, FactureAchat::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
13. $this->assertSame([$fait ? 0 : 1, $fait ? 1 : 0], [Facture::query()->count(), $this->nombreDEvenements('320', 'brouillon')]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
14. $this->assertSame([$fait ? 1 : 2, $fait ? 1 : 0], [Facture::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite, $this->nombreDEvenements('323', 'brouillon')]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
15. $this->assertSame($fait ? 1 : 0, Facture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
16. $this->assertSame($fait, Devis::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
17. $this->assertSame($fait ? 3 : 1, Devis::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
18. $this->assertSame($fait ? StatutDevis::Accepte : StatutDevis::Envoye, Devis::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
19. $this->assertSame($fait ? StatutDevis::Refuse : StatutDevis::Envoye, Devis::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
20. $this->assertSame($fait ? 1 : 0, Devis::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
21. $this->assertSame($fait, Devis::query()->findOrFail($parametres['id'])->numero !== null) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
22. $this->assertSame([$fait, $fait ? 1 : 0], [Devis::query()->findOrFail($parametres['id'])->numero !== null, EnvoiDocument::query()->count()]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
23. $this->assertSame($fait ? 1 : 0, BordereauDetaxe::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
24. $this->assertSame($fait ? 1 : 0, PreuveOperation::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
25. $this->assertSame($fait, Client::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
26. $this->assertSame(! $fait, Produit::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
27. $this->assertSame($fait ? 1 : 0, $this->nombreDEvenements('323', 'caisse')) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
28. $this->assertSame($fait ? 1 : 0, $this->nombreDEvenements('320', 'caisse')) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
29. $this->assertSame($fait ? 1 : 0, InventaireOuverture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
30. $this->assertSame($fait ? 12 : 10, InventaireOuverture::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
31. $this->assertSame($fait ? 0 : 1, InventaireOuverture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
32. $this->assertSame($fait ? StatutFactureAchat::Validee : StatutFactureAchat::Brouillon, FactureAchat::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
33. $this->assertSame($fait ? 8 : 5, FactureAchat::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
34. $this->assertSame($fait ? 'Coque bleue' : 'Coque rouge', Produit::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
35. $this->assertSame($fait ? '5.50' : '20.00', Produit::query()->findOrFail($parametres['id'])->taux_tva) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
36. $this->assertSame($fait ? 'Martin et fils' : 'Martin', Client::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
37. $this->assertSame($fait ? 'Grossiste du Sud' : 'Grossiste', Fournisseur::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
38. $this->assertSame($fait ? 'Diagnostic complet' : 'Diagnostic', Service::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
39. $this->assertSame($fait ? 1 : 0, Client::query()->where('nom', 'Nouveau client')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
40. $this->assertSame($fait ? 1 : 0, Fournisseur::query()->where('nom', 'Nouveau fournisseur')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
41. $this->assertSame($fait ? 1 : 0, Service::query()->where('nom', 'Nouveau service')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
42. $this->assertSame($fait ? 45 : 30, app(TenantContext::class)->magasin()->fresh()->delai_paiement_jours) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
43. $this->assertSame([], $this->abandonsEtRetraitsApresLaFermeture())
44. $this->assertNotNull($fermeture) ⟵ GestesPendantLaFermetureConcurrenceTest::abandonsEtRetraitsApresLaFermeture()
45. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
46. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
47. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_geste_commence_dans_le_magasin_ferme_est_refuse_avant_sa_reouverture_comme_apres`

- **Ligne** : 219
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_etablissement_deja_ferme`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `preparer()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `MAGASIN_FERME`, `GESTES`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->verifier($geste, false, $parametres)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (45) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($faire, LogicException::class, self::MAGASIN_FERME)
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser() → TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser() → TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser() → TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser()
7. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GestesPendantLaFermetureConcurrenceTest::croiser() → TestCase::attendreLeProcessusConcurrent()
8. $this->assertTrue($resultat->failed(), $resultat->output())
9. $this->assertStringContainsString(LecteurDesDroits::REFUS, $resultat->errorOutput())
10. $this->assertSame($fait ? 1 : 0, FactureAchat::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
11. $this->assertSame($fait ? 0 : 1, FactureAchat::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
12. $this->assertSame([$fait ? 0 : 1, $fait ? 1 : 0], [Facture::query()->count(), $this->nombreDEvenements('320', 'brouillon')]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
13. $this->assertSame([$fait ? 1 : 2, $fait ? 1 : 0], [Facture::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite, $this->nombreDEvenements('323', 'brouillon')]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
14. $this->assertSame($fait ? 1 : 0, Facture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
15. $this->assertSame($fait, Devis::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
16. $this->assertSame($fait ? 3 : 1, Devis::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
17. $this->assertSame($fait ? StatutDevis::Accepte : StatutDevis::Envoye, Devis::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
18. $this->assertSame($fait ? StatutDevis::Refuse : StatutDevis::Envoye, Devis::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
19. $this->assertSame($fait ? 1 : 0, Devis::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
20. $this->assertSame($fait, Devis::query()->findOrFail($parametres['id'])->numero !== null) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
21. $this->assertSame([$fait, $fait ? 1 : 0], [Devis::query()->findOrFail($parametres['id'])->numero !== null, EnvoiDocument::query()->count()]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
22. $this->assertSame($fait ? 1 : 0, BordereauDetaxe::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
23. $this->assertSame($fait ? 1 : 0, PreuveOperation::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
24. $this->assertSame($fait, Client::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
25. $this->assertSame(! $fait, Produit::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
26. $this->assertSame($fait ? 1 : 0, $this->nombreDEvenements('323', 'caisse')) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
27. $this->assertSame($fait ? 1 : 0, $this->nombreDEvenements('320', 'caisse')) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
28. $this->assertSame($fait ? 1 : 0, InventaireOuverture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
29. $this->assertSame($fait ? 12 : 10, InventaireOuverture::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
30. $this->assertSame($fait ? 0 : 1, InventaireOuverture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
31. $this->assertSame($fait ? StatutFactureAchat::Validee : StatutFactureAchat::Brouillon, FactureAchat::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
32. $this->assertSame($fait ? 8 : 5, FactureAchat::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
33. $this->assertSame($fait ? 'Coque bleue' : 'Coque rouge', Produit::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
34. $this->assertSame($fait ? '5.50' : '20.00', Produit::query()->findOrFail($parametres['id'])->taux_tva) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
35. $this->assertSame($fait ? 'Martin et fils' : 'Martin', Client::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
36. $this->assertSame($fait ? 'Grossiste du Sud' : 'Grossiste', Fournisseur::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
37. $this->assertSame($fait ? 'Diagnostic complet' : 'Diagnostic', Service::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
38. $this->assertSame($fait ? 1 : 0, Client::query()->where('nom', 'Nouveau client')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
39. $this->assertSame($fait ? 1 : 0, Fournisseur::query()->where('nom', 'Nouveau fournisseur')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
40. $this->assertSame($fait ? 1 : 0, Service::query()->where('nom', 'Nouveau service')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
41. $this->assertSame($fait ? 45 : 30, app(TenantContext::class)->magasin()->fresh()->delai_paiement_jours) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
42. $this->assertSame(StatutMagasin::Actif, $magasin->fresh()->statut)
43. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
44. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
45. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_geste_qui_attendait_la_suspension_de_son_auteur_est_refuse_sans_rien_ecrire`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_compte_suspendu_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `preparer()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `GESTES`, `GESTES_JUSQU_AU_BOUT`.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `$this->verifier($geste, false, $parametres)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (42) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed(), $resultat->output())
6. $this->assertStringContainsString(LecteurDesDroits::REFUS, $resultat->errorOutput())
7. $this->assertTrue($responsable->fresh()->estSuspendu())
8. $this->assertSame($fait ? 1 : 0, FactureAchat::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
9. $this->assertSame($fait ? 0 : 1, FactureAchat::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
10. $this->assertSame([$fait ? 0 : 1, $fait ? 1 : 0], [Facture::query()->count(), $this->nombreDEvenements('320', 'brouillon')]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
11. $this->assertSame([$fait ? 1 : 2, $fait ? 1 : 0], [Facture::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite, $this->nombreDEvenements('323', 'brouillon')]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
12. $this->assertSame($fait ? 1 : 0, Facture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
13. $this->assertSame($fait, Devis::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
14. $this->assertSame($fait ? 3 : 1, Devis::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
15. $this->assertSame($fait ? StatutDevis::Accepte : StatutDevis::Envoye, Devis::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
16. $this->assertSame($fait ? StatutDevis::Refuse : StatutDevis::Envoye, Devis::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
17. $this->assertSame($fait ? 1 : 0, Devis::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
18. $this->assertSame($fait, Devis::query()->findOrFail($parametres['id'])->numero !== null) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
19. $this->assertSame([$fait, $fait ? 1 : 0], [Devis::query()->findOrFail($parametres['id'])->numero !== null, EnvoiDocument::query()->count()]) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
20. $this->assertSame($fait ? 1 : 0, BordereauDetaxe::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
21. $this->assertSame($fait ? 1 : 0, PreuveOperation::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
22. $this->assertSame($fait, Client::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
23. $this->assertSame(! $fait, Produit::withTrashed()->findOrFail($parametres['id'])->trashed()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
24. $this->assertSame($fait ? 1 : 0, $this->nombreDEvenements('323', 'caisse')) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
25. $this->assertSame($fait ? 1 : 0, $this->nombreDEvenements('320', 'caisse')) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
26. $this->assertSame($fait ? 1 : 0, InventaireOuverture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
27. $this->assertSame($fait ? 12 : 10, InventaireOuverture::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
28. $this->assertSame($fait ? 0 : 1, InventaireOuverture::query()->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
29. $this->assertSame($fait ? StatutFactureAchat::Validee : StatutFactureAchat::Brouillon, FactureAchat::query()->findOrFail($parametres['id'])->statut) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
30. $this->assertSame($fait ? 8 : 5, FactureAchat::query()->findOrFail($parametres['id'])->lignes()->sole()->quantite) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
31. $this->assertSame($fait ? 'Coque bleue' : 'Coque rouge', Produit::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
32. $this->assertSame($fait ? '5.50' : '20.00', Produit::query()->findOrFail($parametres['id'])->taux_tva) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
33. $this->assertSame($fait ? 'Martin et fils' : 'Martin', Client::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
34. $this->assertSame($fait ? 'Grossiste du Sud' : 'Grossiste', Fournisseur::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
35. $this->assertSame($fait ? 'Diagnostic complet' : 'Diagnostic', Service::query()->findOrFail($parametres['id'])->nom) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
36. $this->assertSame($fait ? 1 : 0, Client::query()->where('nom', 'Nouveau client')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
37. $this->assertSame($fait ? 1 : 0, Fournisseur::query()->where('nom', 'Nouveau fournisseur')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
38. $this->assertSame($fait ? 1 : 0, Service::query()->where('nom', 'Nouveau service')->count()) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
39. $this->assertSame($fait ? 45 : 30, app(TenantContext::class)->magasin()->fresh()->delai_paiement_jours) ⟵ GestesPendantLaFermetureConcurrenceTest::verifier()
40. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
41. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
42. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
