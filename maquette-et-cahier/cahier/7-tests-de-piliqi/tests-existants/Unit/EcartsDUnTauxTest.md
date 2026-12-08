# `tests/Unit/EcartsDUnTauxTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (2)
- **Objet** : Montants d'un achat tels que la facture du fournisseur les écrit.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 3 ; sorts : garder 2

## `test_chaque_ecart_au_dela_de_la_tolerance_a_son_avertissement`

- **Ligne** : 17
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([sprintf(EcartsDUnTaux::AVERTISSEMENT_HT, 'Carnet', '5,03 €', '0,03 €', '5,00 €'), sprintf(EcartsDUnTaux::AVERTISSEMENT_TVA, '20 %', '3,10 €', '0,10 €', '3,00 €'),], $ecarts->avertissements())
~~~~~

## `test_la_tva_tolere_un_centime_par_ligne_et_les_avertissements_se_suivent_dans_leur_ordre`

- **Ligne** : 38
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new EcartsDUnTaux(2000, 1500, 300, 303, $lignes))` ; `(new EcartsDUnTaux(2000, 1500, 300, 297, $lignes))` ; `(new EcartsDUnTaux(2000, 1500, 300, 304, $lignes))` ; `(new EcartsDUnTaux(2000, 1500, 300, 296, $lignes))` ; `(new EcartsDUnTaux(2000, 1497, 300, 300, $avecUnHtEcarte))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([false, false, true, true, true], [(new EcartsDUnTaux(2000, 1500, 300, 303, $lignes))->depasseLaTolerance(), (new EcartsDUnTaux(2000, 1500, 300, 297, $lignes))->depasseLaTolerance(), (new EcartsDUnTaux(2000, 1500, 300, 304, $lignes))->depasseLaTolerance(), (new EcartsDUnTaux(2000, 1500, 300, 296, $lignes))->tvaHorsTolerance(), (new EcartsDUnTaux(2000, 1497, 300, 300, $avecUnHtEcarte))->depasseLaTolerance(),])
2. $this->assertSame([sprintf(EcartsDUnTaux::AVERTISSEMENT_HT, 'Stylo', '4,97 €', '0,03 €', '5,00 €')], (new EcartsDUnTaux(2000, 1497, 300, 300, $avecUnHtEcarte))->avertissements(),)
~~~~~
