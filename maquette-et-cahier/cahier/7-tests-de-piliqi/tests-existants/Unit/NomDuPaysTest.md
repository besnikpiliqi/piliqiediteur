# `tests/Unit/NomDuPaysTest.php`

- **Sort du fichier** : garder
- **Module** : 4 (3)
- **Objet** : Pays d'une fiche du catalogue.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 9 ; sorts : garder 3

## `test_un_code_connu_s_ecrit_par_son_nom_francais`

- **Ligne** : 15
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('France', NomDuPays::de('FR'))
2. $this->assertSame('France', NomDuPays::de(' fr '))
3. $this->assertSame('Belgique', NomDuPays::de('BE'))
4. $this->assertSame('Guadeloupe', NomDuPays::de('GP'))
~~~~~

## `test_un_code_vide_ne_dit_rien`

- **Ligne** : 23
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertNull(NomDuPays::de(null))
2. $this->assertNull(NomDuPays::de(''))
3. $this->assertNull(NomDuPays::de(' '))
~~~~~

## `test_un_code_inconnu_reste_tel_quel`

- **Ligne** : 30
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame('XX', NomDuPays::de('xx'))
2. $this->assertSame('ZZ', NomDuPays::de('ZZ'))
~~~~~
