# `tests/Unit/ModePaiementTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (2)
- **Objet** : Calcul des ventes et des paiements.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 3 ; sorts : garder 2

## `test_chaque_mode_a_son_abreviation_a_cote_de_son_nom_entier`

- **Ligne** : 16
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['virement' => ['VIR', 'Virement'], 'cheque' => ['CHQ', 'Chèque'], 'especes' => ['ESP', 'Espèces'], 'carte_bancaire' => ['CB', 'Carte bancaire'], 'prelevement' => ['PRLV', 'Prélèvement']], array_combine(array_map(fn (ModePaiement $mode): string => $mode->value, ModePaiement::cases()), array_map(fn (ModePaiement $mode): array => [$mode->abreviation(), $mode->getLabel()], ModePaiement::cases()),),)
~~~~~

## `test_l_ordre_des_releves_compte_chaque_mode_une_fois_les_especes_d_abord`

- **Ligne** : 27
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([ModePaiement::Especes, ModePaiement::CarteBancaire, ModePaiement::Cheque, ModePaiement::Virement, ModePaiement::Prelevement], ModePaiement::dansLOrdreDesReleves())
2. $this->assertEqualsCanonicalizing(ModePaiement::cases(), ModePaiement::dansLOrdreDesReleves())
~~~~~
