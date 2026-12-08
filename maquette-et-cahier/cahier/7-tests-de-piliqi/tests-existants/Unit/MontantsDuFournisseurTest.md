# `tests/Unit/MontantsDuFournisseurTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (4)
- **Objet** : Montants d'un achat tels que la facture du fournisseur les écrit.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 7 ; sorts : garder 4

## `test_seuls_les_taux_lisibles_et_les_montants_ecrits_comptent`

- **Ligne** : 17
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([2000 => 400], $montants->tvaParTaux)
2. $this->assertSame([2000 => 2000], $montants->baseParTaux)
3. $this->assertNull($montants->totalTtc)
4. $this->assertTrue($montants->confirmation)
~~~~~

## `test_une_saisie_sans_taux_ni_total_ne_dit_rien`

- **Ligne** : 36
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([[], [], 2400, false], [$montants->tvaParTaux, $montants->baseParTaux, $montants->totalTtc, $montants->confirmation])
~~~~~

## `test_la_saisie_se_retient_tout_entiere_pour_distinguer_une_demande`

- **Ligne** : 48
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new MontantsDuFournisseur([2000 => 400], [2000 => 2000], 2400, true))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['tva_par_taux' => [2000 => 400], 'base_par_taux' => [2000 => 2000], 'total_ttc' => 2400, 'confirmation' => true], (new MontantsDuFournisseur([2000 => 400], [2000 => 2000], 2400, true))->enTableau(),)
~~~~~

## `test_aucun_montant_ecrit_ne_confirme_rien`

- **Ligne** : 59
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([[], [], null, false], [$aucun->tvaParTaux, $aucun->baseParTaux, $aucun->totalTtc, $aucun->confirmation])
~~~~~
