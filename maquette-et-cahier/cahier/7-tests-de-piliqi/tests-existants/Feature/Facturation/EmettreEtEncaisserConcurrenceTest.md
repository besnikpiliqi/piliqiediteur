# `tests/Feature/Facturation/EmettreEtEncaisserConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 11 ; sorts : adapter 1

## `test_deux_emettre_et_encaisser_simultanes_du_meme_brouillon_n_emettent_et_n_encaissent_qu_une_fois`

- **Ligne** : 41
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->failed(), $resultat->output())
6. $this->assertStringContainsString(sprintf(EmettreFactureAction::REFUS_DEJA_EMISE, $facture->numero), $resultat->errorOutput())
7. $this->assertSame([StatutFacture::Payee, 1], [$facture->statut, Facture::query()->whereNotNull('numero')->count()])
8. $this->assertSame([['especes', '40.00'], ['carte_bancaire', '60.00']], Paiement::query()->orderBy('id')->get()->map(fn (Paiement $paiement): array => [$paiement->mode_paiement->value, $paiement->montant])->all())
9. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
