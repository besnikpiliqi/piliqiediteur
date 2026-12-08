# `tests/Feature/Facturation/TelechargementDesDocumentsConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (2)
- **Objet** : Téléchargement des documents par période.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 18 ; sorts : adapter 2

## `test_deux_demandes_simultanees_ne_depassent_jamais_dix_par_heure`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `DOSSIER`.
- **Geste** : `$this->vendreUnTicket($magasin)` ; `app(TenantContext::class)` ; `(new TelechargementDeDocuments)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed(), $resultat->output())
6. $this->assertStringContainsString(DemanderLeTelechargementDesDocumentsAction::REFUS_PAR_HEURE, $resultat->errorOutput())
7. $this->assertSame([TelechargementDeDocuments::PAR_HEURE_AU_PLUS, 1], [TelechargementDeDocuments::demandesDepuis($proprietaire, self::aParis('2026-03-10 09:00:00'))->count(), TelechargementDeDocuments::demandesDepuis($proprietaire, self::aParis('2026-03-10 09:00:00'))->where('statut', StatutDuTelechargement::Pret->value)->count()],)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_export_pendant_une_emission_ne_voit_la_facture_qu_une_fois_emise`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-03-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket($magasin)` ; `app(TenantContext::class)` ; `app(CreerFactureAction::class)` ; `->handle( $responsable, Client::factory()->professionnel()->create(['nom' => 'Hôtel des Pins']), [['produit_id' => Produit::query()->where('reference…` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertSame([$ticket->numero], json_decode(trim($resultat->output()), true))
7. $this->assertSame([$ticket->numero, $facture->numero], self::numerosDesVentes($magasinId, $proprietaireId))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
