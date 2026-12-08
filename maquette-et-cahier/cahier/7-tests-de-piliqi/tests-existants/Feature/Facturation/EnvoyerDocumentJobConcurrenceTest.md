# `tests/Feature/Facturation/EnvoyerDocumentJobConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (3)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 46 ; sorts : adapter 3

## `test_un_devis_modifie_pendant_le_depart_de_son_e_mail_part_tel_qu_il_a_ete_demande_ou_ne_part_pas`

- **Ligne** : 109
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `produit()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `DEVIS_MODIFIE`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::responsableDeTest($magasin), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['date_validite' => '2026…` ; `app(EnvoyerDocumentAction::class)` ; `->handle($proprietaire, $devis, 'client@exemple.fr', null)` ; `(new EnvoyerDocumentJob($magasinId, $envoiId))` ; `->handle()` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ EnvoyerDocumentJobConcurrenceTest::concurrencerApresLaPremiereRequete() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertStringContainsString("Votre devis {$devis->fresh()->numero} d'un montant de 120,00 € TTC vous attend en ligne", $html)
8. $this->assertStringNotContainsString('600,00', $html)
9. $this->assertSame([], $mail->attachments())
10. $this->assertSame(StatutEnvoi::Envoye, $envoi->statut)
11. $this->assertSame([StatutEnvoi::Echec, self::DEVIS_MODIFIE], [$envoi->statut, $envoi->erreur])
12. $this->assertSame(1, $proprietaire->notifications()->where('type', EnvoiDocumentEchoue::class)->count())
13. $this->assertSame([StatutDevis::Brouillon, '600.00'], [$devis->statut, $devis->total_ttc])
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_relance_dont_la_facture_est_payee_pendant_son_depart_dit_ce_qui_restait_du_ou_ne_part_pas`

- **Ligne** : 179
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `factureEchueLe30Septembre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FACTURE_REGLEE`.
- **Geste** : `app(EnvoyerDocumentAction::class)` ; `(new EnvoyerDocumentJob($magasinId, $relanceId))` ; `->handle()` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ EnvoyerDocumentJobConcurrenceTest::concurrencerApresLaPremiereRequete() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertStringContainsString('il reste 120,00 € à payer', $html)
8. $this->assertStringNotContainsString('il reste 0,00 €', $html)
9. $this->assertStringContainsString('il reste 120,00 € à payer', $relance->message)
10. $this->assertSame(StatutEnvoi::Envoye, $relance->statut)
11. $this->assertSame([StatutEnvoi::Echec, self::FACTURE_REGLEE], [$relance->statut, $relance->erreur])
12. $this->assertSame(1, $proprietaire->notifications()->where('type', EnvoiDocumentEchoue::class)->count())
13. $this->assertSame(StatutFacture::Payee, $facture->fresh()->statut)
14. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_depart_d_un_e_mail_et_un_autre_geste_simultanes_passent_l_un_apres_l_autre_sans_interblocage`

- **Ligne** : 270
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `preparer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MAGASIN_FERME`.
- **Geste** : `(new EnvoyerDocumentJob($magasinId, $envoiId))` ; `->handle()` ; `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `$this->verifierLeGeste($geste, $parametres)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertSame(StatutMagasin::Ferme, $magasin->statut) ⟵ EnvoyerDocumentJobConcurrenceTest::verifierLeGeste()
7. $this->assertSame(StatutMagasin::Actif, $magasin->statut) ⟵ EnvoyerDocumentJobConcurrenceTest::verifierLeGeste()
8. $this->assertSame(StatutFacture::Emise, Facture::query()->findOrFail($parametres['id'])->statut) ⟵ EnvoyerDocumentJobConcurrenceTest::verifierLeGeste()
9. $this->assertSame(StatutFactureAchat::Validee, FactureAchat::query()->findOrFail($parametres['id'])->statut) ⟵ EnvoyerDocumentJobConcurrenceTest::verifierLeGeste()
10. $this->assertTrue(self::responsableDeTest($magasin)->estSuspendu()) ⟵ EnvoyerDocumentJobConcurrenceTest::verifierLeGeste()
11. $this->assertSame([$refus === null ? StatutEnvoi::Envoye : StatutEnvoi::Echec, $refus], [$envoi->statut, $envoi->erreur])
12. $this->assertSame($refus === null ? 1 : 0, Mail::sent(DocumentMail::class)->count())
13. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
