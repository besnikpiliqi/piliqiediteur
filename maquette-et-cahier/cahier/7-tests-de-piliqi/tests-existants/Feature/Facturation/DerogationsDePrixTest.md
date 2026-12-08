# `tests/Feature/Facturation/DerogationsDePrixTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (2)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 8 ; sorts : adapter 2

## `test_seules_les_lignes_derogatoires_ont_leur_phrase_dans_l_ordre_des_lignes`

- **Ligne** : 37
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Service (auPrixDe)`, `Service` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['stylo' => 'Vendre « Stylo » à 2,00 € au lieu de 2,50 €, le prix de sa fiche, '.DerogationsDePrix::AUTORISATION.'.', 'pose_remisee' => 'Accorder une remise de 12,5 % sur « Pose » '.DerogationsDePrix::AUTORISATION.'.', 'conseil' => 'Le prix du service « Conseil » n\'est pas fixé : demandez à un responsable.', 'pose_plus_chere' => 'Vendre « Pose » à 30,00 € au lieu de 25,00 €, son prix de référence, '.DerogationsDePrix::AUTORISATION.'.', 'pose_a_10' => 'Vendre « Pose » à 10 % de TVA au lieu de 20 %, le taux de son prix de référence, '.DerogationsDePrix::AUTORISATION.'.',], $introduites)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_deja_accordee_ne_couvre_qu_une_ligne_en_tout_point_identique`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Produit`, `Service (auPrixDe)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([], $this->introduites($avant, [$remise, $poseRemisee]))
2. $this->assertSame([1], array_keys($this->introduites($avant, [$remise, $remise])))
3. $this->assertSame([0, 1, 2, 3, 4], array_keys($this->introduites($avant, [[...$remise, 'quantite' => 3], [...$remise, 'produit_id' => $carnet->id], [...$remise, 'prix_unitaire_ttc' => '11.00'], [...$remise, 'remise_pourcentage' => '6'], [...$poseRemisee, 'taux_tva' => '10'],])))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
