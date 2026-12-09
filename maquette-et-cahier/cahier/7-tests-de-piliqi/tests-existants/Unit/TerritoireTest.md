# `tests/Unit/TerritoireTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (6)
- **Objet** : Territoire d'un établissement lu au répertoire Sirene.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 9 ; sorts : adapter 1, garder 5

## `test_le_territoire_se_lit_au_code_commune`

- **Ligne** : 41
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, Territoire::depuisLeRepertoire($codeCommune, $codePostal))
~~~~~

## `test_le_territoire_se_deduit_du_pays_et_du_code_postal`

- **Ligne** : 73
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($attendu, Territoire::depuisCodePostal($pays, $codePostal))
2. $this->assertSame($attendu, Territoire::depuisLeRepertoire(null, $codePostal))
~~~~~

## `test_sans_code_commune_ni_code_postal_le_territoire_est_inconnu`

- **Ligne** : 82
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertNull(Territoire::depuisLeRepertoire(null, null))
2. $this->assertNull(Territoire::depuisLeRepertoire('', ' '))
~~~~~

## `test_chaque_territoire_donne_son_territoire_de_tva_et_son_taux`

- **Ligne** : 107
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($tva, $territoire->tva())
2. $this->assertSame($taux, $territoire->tva()->tauxNormal())
~~~~~

## `test_seuls_la_guyane_et_mayotte_ne_sont_pas_encore_pris_en_charge`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/TerritoireTest` · `test_cinq_territoires_hors_de_la_tva_dont_la_guyane_et_mayotte`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A13 : la Guyane et Mayotte entrent dans PILIQI, sans TVA (`societe-et-etablissements.md`, « Territoires » ; `territoires-et-ventes-hors-de-france.md`, « Territoires ») ; L02 ajoute Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon, hors de la TVA eux aussi, et `estPrisEnCharge()` devient faux pour ces cinq territoires jusqu'à L11, qui retire la méthode avec le refus ; l'assertion se garde, avec cette liste de cinq au lieu de [Guyane, Mayotte].
- **Assertions** (1) :

~~~~~
1. $this->assertSame([Territoire::Guyane, Territoire::Mayotte], array_values(array_filter(Territoire::cases(), fn (Territoire $territoire): bool => ! $territoire->estPrisEnCharge())),)
~~~~~

## `test_le_departement_d_outre_mer_se_deduit_du_territoire`

- **Ligne** : 138
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, $territoire->departement())
~~~~~
