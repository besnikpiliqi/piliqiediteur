# `tests/Unit/AchatsParProduitTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (7)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 12 ; sorts : adapter 4, garder 3

## `test_seuls_les_achats_des_douze_mois_de_la_periode_comptent`

- **Ligne** : 36
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOIS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([['nom' => 'Lampe', 'achats' => [['k' => 0, 'j' => 1, 'q' => 2, 'c' => 500], ['k' => 11, 'j' => 30, 'q' => 3, 'c' => 600]]]], $produits)
~~~~~

## `test_les_achats_d_un_produit_se_rangent_par_jour_puis_par_rang_de_validation`

- **Ligne** : 53
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOIS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([400, 500, 600, 800], array_column($produits[0]['achats'], 'c'))
2. $this->assertSame([2, 3, 3, 3], array_column($produits[0]['achats'], 'k'))
~~~~~

## `test_les_produits_de_deux_magasins_ne_se_melangent_jamais_et_se_rangent_par_identifiant`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOIS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['Bougie', 'Lampe', 'Lampe'], array_column($produits, 'nom'))
2. $this->assertSame([[300], [500, 600], [2000, 2200]], array_map(fn (array $produit): array => array_column($produit['achats'], 'c'), $produits))
~~~~~

## `test_un_meme_identifiant_dans_deux_magasins_reste_deux_groupes`

- **Ligne** : 89
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOIS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (2) :

~~~~~
1. $this->assertCount(2, $produits)
2. $this->assertSame(['Lampe · Lyon Centre', 'Lampe · Villeurbanne'], array_column($produits, 'nom'))
~~~~~

## `test_le_nom_dit_le_magasin_seulement_quand_plusieurs_sont_comptes`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOIS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (2) :

~~~~~
1. $this->assertSame('Lampe · Lyon Centre', AchatsParProduit::depuis($lignes, self::MOIS, true, [1 => 'Lyon Centre'])[0]['nom'])
2. $this->assertSame('Lampe', AchatsParProduit::depuis($lignes, self::MOIS, false, [1 => 'Lyon Centre'])[0]['nom'])
~~~~~

## `test_le_nom_d_un_magasin_qui_manque_est_refuse`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOIS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (1) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
~~~~~

## `test_aucune_ligne_ne_donne_aucun_produit`

- **Ligne** : 119
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOIS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([], AchatsParProduit::depuis([], self::MOIS, false))
2. $this->assertSame([], AchatsParProduit::depuis([self::ligne(1, 5, 'Lampe', '2024-03-04', 1)], self::MOIS, false))
~~~~~
