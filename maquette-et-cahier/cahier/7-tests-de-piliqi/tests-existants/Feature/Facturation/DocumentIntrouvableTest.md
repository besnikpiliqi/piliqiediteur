# `tests/Feature/Facturation/DocumentIntrouvableTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (2)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 12 ; sorts : adapter 2

## `test_un_geste_sur_un_brouillon_supprime_entre_temps_le_dit_sans_rien_ecrire`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $geste($copie), LogicException::class, $refus)
3. $this->assertFalse($copie->newQuery()->whereKey($copie->getKey())->exists())
4. $this->assertSame([0, 0, 0], [EnvoiDocument::query()->count(), MouvementStock::query()->count(), Produit::query()->where('nom', 'Carnet A5')->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_geste_sur_un_devis_d_un_autre_magasin_le_dit_sans_rien_ecrire`

- **Ligne** : 133
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set($this->ouvrirUnAutreMagasin($this->magasin))` ; `->set($this->magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $geste($devis), LogicException::class, Devis::REFUS_INTROUVABLE)
3. $this->assertSame($avant, Devis::query()->findOrFail($devis->id)->getAttributes())
4. $this->assertSame(0, Facture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
