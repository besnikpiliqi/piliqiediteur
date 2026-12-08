# `tests/Unit/DocumentChiffreTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (3)
- **Objet** : Montants d'un achat tels que la facture du fournisseur les écrit.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 6 ; sorts : garder 3

## `test_la_tva_proposee_d_un_taux_d_un_achat_est_celle_que_piliqi_a_calculee`

- **Ligne** : 17
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame('20.00', $achat->tvaProposee('20.00'))
2. $this->assertSame('0.55', $achat->tvaProposee('5.50'))
~~~~~

## `test_un_taux_que_l_achat_ne_facture_pas_est_refuse`

- **Ligne** : 28
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(LogicException::class)
2. $this->expectExceptionMessage('Le document ne propose aucune TVA au taux 5.50.')
~~~~~

## `test_une_vente_ne_propose_aucune_tva`

- **Ligne** : 40
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(LogicException::class)
2. $this->expectExceptionMessage('Le document ne propose aucune TVA au taux 20.00.')
~~~~~
