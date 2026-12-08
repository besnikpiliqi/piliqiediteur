# `tests/Feature/Facturation/ActionsUniquesConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (1)
- **Objet** : Demandes répétées : jeton unique de chaque geste.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 11 ; sorts : adapter 1

## `test_deux_demandes_simultanees_avec_le_meme_jeton_ne_font_qu_un_effet`

- **Ligne** : 38
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` · `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois`
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
6. $this->assertSame((string) $ticket->id, $resultat->output())
7. $this->assertSame([1, 1, 1], [Facture::query()->count(), Paiement::query()->count(), ActionTraitee::query()->count()])
8. $this->assertSame(1, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente->value)->count())
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
