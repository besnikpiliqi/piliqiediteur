# `tests/Feature/Achats/TvaDesAchatsParTauxTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (3)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 12 ; sorts : adapter 3

## `test_une_facture_d_achat_de_trois_lignes_a_10_01_euros_porte_6_01_euros_de_tva`

- **Ligne** : 69
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['10.01', '2.00', '12.01'], ['10.01', '2.00', '12.01'], ['10.01', '2.01', '12.02'], ['27.03', '1.49', '28.52'],], $this->montantsDesLignes($factureAchat))
2. $this->assertSame(['57.06', '7.50', '64.56'], [$factureAchat->total_ht, $factureAchat->total_tva, $factureAchat->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fournisseur_de_toute_la_ligne_rend_exactement_sa_tva`

- **Ligne** : 87
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $troisieme->id, 'quant…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $troisieme->id, 'quantite' => 1], ['ligne_achat_id' => $premiere->id, 'quantite' => 1]…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['10.01', '2.01', '12.02'], ['10.01', '2.00', '12.01']], $avoir->lignes()->orderBy('ordre')->get()->map(fn (object $ligne): array => [$ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])->all(),)
2. $this->assertSame(['20.02', '4.01', '24.03'], [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cout_unitaire_et_le_cout_moyen_ne_changent_pas`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([98098, 98098, 98098, 88288], $lignes->map(fn (object $ligne): int => $ligne->coutUnitaireHt())->all())
2. $this->assertSame([['9.8098', 1], ['9.8098', 1], ['9.8098', 1], ['8.8288', 3]], $lignes->map(fn (object $ligne): array => [$ligne->produit->fresh()->cmup_ht, $ligne->produit->mouvementsStock()->where('type', TypeMouvementStock::ReceptionAchat)->sole()->quantite])->all(),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
