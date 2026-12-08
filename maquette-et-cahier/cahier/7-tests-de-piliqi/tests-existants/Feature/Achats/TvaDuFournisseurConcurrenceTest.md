# `tests/Feature/Achats/TvaDuFournisseurConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (1)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 10 ; sorts : adapter 1

## `test_deux_confirmations_simultanees_du_meme_ecart_n_en_inscrivent_qu_une`

- **Ligne** : 36
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [self::ligne($produit->id)], ['date_facture' => '2026-01-15'])` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertTrue($resultat->successful(), $resultat->output().$resultat->errorOutput())
6. $this->assertSame(['4.10', true], [$facture->total_tva, $facture->tva_a_verifier])
7. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::EcartsDuFournisseurConfirmes))
8. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::TvaAVerifierPosee))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
