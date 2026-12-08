# `tests/Unit/PuHtAfficheDesVentesTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (3)
- **Objet** : Calcul des ventes et des paiements.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 6 ; sorts : garder 3

## `test_le_calculateur_n_offre_qu_un_calcul_du_pu_ht_affiche_depuis_le_pu_ttc`

- **Ligne** : 52
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReflectionClass(CalculateurLigne::class))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['prixUnitaireHtAffiche', 'prixUnitaireHtAfficheEnEuros', 'prixUnitaireHtDuMontant', 'prixUnitaireHtExact'], $calculsDuHtDepuisLeTtc)
~~~~~

## `test_aucun_ecran_ni_aucun_pdf_ne_met_en_forme_autrement_le_pu_ht_d_une_vente`

- **Ligne** : 63
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertGreaterThanOrEqual(4, $lignesLues)
2. $this->assertSame([], $fautes)
~~~~~

## `test_le_controle_refuse_l_ancienne_mise_en_forme_du_pu_ht_et_garde_celle_d_un_article`

- **Ligne** : 91
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertTrue(self::arrondiInterdit('? $calculateur->prixUnitaireExact($calculateur->enMillioniemes($ligne->prix_unitaire_ht))'))
2. $this->assertTrue(self::arrondiInterdit("'prix_unitaire_ht' => \$calculateur->prixUnitaireDansUnChamp(\$millioniemes),"))
3. $this->assertFalse(self::arrondiInterdit("'prix_unitaire_ht' => self::puHtDansLeChamp(\$calculateur->enCentiemes(\$ligne->prix_unitaire_ttc), \$calculateur->enCentiemes(\$ligne->taux_tva_du_prix)),"))
~~~~~
