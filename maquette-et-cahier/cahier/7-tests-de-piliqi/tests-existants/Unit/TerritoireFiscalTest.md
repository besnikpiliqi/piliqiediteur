# `tests/Unit/TerritoireFiscalTest.php`

- **Sort du fichier** : garder
- **Module** : 3 (3)
- **Objet** : Territoire fiscal et de TVA d'un établissement.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 3 ; sorts : garder 3

## `test_seuls_les_numeros_de_l_union_et_d_irlande_du_nord_ont_un_prefixe_que_vies_verifie`

- **Ligne** : 30
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($prefixe, TerritoireFiscal::prefixeTvaUe($numeroTva))
~~~~~

## `test_le_departement_d_outre_mer_se_lit_au_pays_ou_au_code_postal`

- **Ligne** : 53
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($departement, TerritoireFiscal::departementDom($pays, $codePostal))
~~~~~

## `test_la_destination_d_une_vente_hors_de_france_se_lit_au_pays_et_au_code_postal`

- **Ligne** : 96
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([$horsUePourDesBiens, $horsUePourDesServices, $destinationUePourDesBiens, $autreEtatMembrePourDesServices], [TerritoireFiscal::estHorsUePourDesBiens($pays, $codePostal), TerritoireFiscal::estHorsUePourDesServices($pays, $codePostal), TerritoireFiscal::estDestinationUePourDesBiens($pays, $codePostal), TerritoireFiscal::estDansUnAutreEtatMembrePourDesServices($pays, $codePostal),],)
~~~~~
