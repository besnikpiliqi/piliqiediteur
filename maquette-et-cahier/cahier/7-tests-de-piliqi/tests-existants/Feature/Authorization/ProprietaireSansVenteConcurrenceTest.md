# `tests/Feature/Authorization/ProprietaireSansVenteConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (2)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 28 ; sorts : adapter 2

## `test_une_vente_et_la_transmission_de_la_propriete_au_vendeur_simultanees_ne_signent_jamais_une_vente_du_proprietaire`

- **Ligne** : 57
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : fabriques : `Client` ; aides : `magasinDUnAdministrateurQuiVend()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->demanderLaTransmission($this->proprietaireDe(Magasin::query()->findOrFail($transmisAvant)), User::query()->findOrFail($administrateurAvant), s…` ; `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($transmisAvant))` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle(User::query()->findOrFail($administrateurAvant), $jeton, self::MOT_DE_PASSE_CHOISI)` ; `$this->demanderLaTransmission($this->proprietaireDe(Magasin::query()->findOrFail($venduAvant)), User::query()->findOrFail($administrateurApres), self…` ; `->handle(User::query()->findOrFail($administrateurApres), $jetonApres, self::MOT_DE_PASSE_CHOISI)` ; `->set(Magasin::query()->findOrFail($venduAvant))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProprietaireSansVenteConcurrenceTest::magasinDUnAdministrateurQuiVend() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($refus->successful(), 'La vente, passée après la transmission, aurait dû être refusée.')
6. $this->assertStringContainsString(LecteurDesDroits::REFUS, $refus->errorOutput())
7. $this->assertSame(RoleSociete::Proprietaire, User::query()->findOrFail($administrateurAvant)->role_societe)
8. $this->assertSame(0, Facture::withoutGlobalScope(MagasinScope::class)->where('magasin_id', $transmisAvant)->count())
9. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProprietaireSansVenteConcurrenceTest::magasinDUnAdministrateurQuiVend() → TestCase::ouvrirUneSociete()
10. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
11. $this->assertInstanceOf(InvokedProcess::class, $transmission)
12. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
13. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
14. $this->assertSame(RoleSociete::Proprietaire, User::query()->findOrFail($administrateurApres)->role_societe)
15. $this->assertSame([(int) $administrateurApres, (int) $administrateurApres], [(int) $ticket->cree_par, (int) $vente->operateur_id])
16. $this->assertLessThan($droits->id, $vente->id, 'La vente est signée avant que la transmission ne fasse de son auteur le propriétaire.')
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_ecrite_en_base_pendant_la_transmission_a_son_auteur_l_attend_puis_est_refusee`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_attend_les_caisses_fermees`
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; aides : `magasinDUnAdministrateurQuiVend()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::table($table)` ; `DB::transaction(function () use ($proprietaireId, $administrateurId): void { DB::table('users')->whereIn('id', [$proprietaireId, $administrateurId])-…` ; `DB::table('affectations')` ; `DB::table('autorisations_societe')` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProprietaireSansVenteConcurrenceTest::magasinDUnAdministrateurQuiVend() → TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($refus->successful(), 'La vente, écrite pendant la transmission, aurait dû l\'attendre puis être refusée.')
6. $this->assertStringContainsString(GardesDeLaVente::MESSAGE, $refus->errorOutput())
7. $this->assertSame(RoleSociete::Proprietaire, User::query()->findOrFail($administrateurId)->role_societe)
8. $this->assertSame(0, DB::table($table)->where($auteur, $administrateurId)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
