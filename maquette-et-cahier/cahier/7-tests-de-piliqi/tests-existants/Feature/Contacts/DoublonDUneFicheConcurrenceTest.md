# `tests/Feature/Contacts/DoublonDUneFicheConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (2)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 17 ; sorts : adapter 2

## `test_un_siret_enregistre_par_un_collegue_pendant_une_modification_la_fait_refuser_avec_un_message`

- **Ligne** : 41
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerUneFicheAction::class)` ; `->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), Fournisseur::class, ['nom' => 'Grossiste du Sud', 's…` ; `app(ModifierUneFicheAction::class)` ; `->handle($responsable, $fournisseur, FicheLue::de($fournisseur)->valeurs(), ['siret' => '73282932000074'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($responsable, $fournisseur, FicheLue::de($fournisseur)->valeurs(), ['siret' => '73282932000074']), LogicException::class, DoublonDUneFiche::SIRET_PRIS,)
4. $this->assertInstanceOf(InvokedProcess::class, $creation)
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
7. $this->assertNull($fournisseur->fresh()->siret)
8. $this->assertSame(['Grossiste du Sud'], Fournisseur::query()->where('siret', '73282932000074')->pluck('nom')->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_siret_enregistre_en_meme_temps_par_deux_magasins_de_la_societe_n_est_accepte_qu_une_fois`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($lyon1)` ; `app(CreerUneFicheAction::class)` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'siret' => '73282932000074'])` ; `app(TenantContext::class)` ; `->set($magasin)` ; `->handle(User::query()->whereKey($magasin->societe->proprietaire()->value('id'))->firstOrFail(), Fournisseur::class, ['nom' => 'Grossiste de Villeurb…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
5. $this->assertSame(['Grossiste Lyonnais'], Fournisseur::query()->where('siret', '73282932000074')->pluck('nom')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
