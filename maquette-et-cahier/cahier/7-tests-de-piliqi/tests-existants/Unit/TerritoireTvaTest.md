# `tests/Unit/TerritoireTvaTest.php`

- **Sort du fichier** : adapter
- **Module** : 3 (3)
- **Objet** : Territoire fiscal et de TVA d'un établissement.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 3 ; sorts : adapter 1, garder 2

## `test_le_taux_propose_est_le_taux_normal_du_territoire`

- **Ligne** : 27
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, $territoire->tauxNormal())
~~~~~

## `test_un_taux_hors_de_ceux_en_vigueur_est_signale`

- **Ligne** : 48
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (1) :

~~~~~
1. $this->assertSame($aide, $territoire->aideSiTauxInhabituel($taux))
~~~~~

## `test_les_taux_particuliers_de_la_corse_et_des_departements_d_outre_mer_passent_sans_avertissement`

- **Ligne** : 77
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertNull($territoire->aideSiTauxInhabituel($taux))
~~~~~
