# `tests/Unit/PartDeReglementTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (9)
- **Objet** : Calcul des ventes et des paiements.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 14 ; sorts : garder 9

## `test_une_part_sans_montant_positif_est_refusee`

- **Ligne** : 30
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new LogicException(PartDeReglement::MONTANT_NON_POSITIF))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectExceptionObject(new LogicException(PartDeReglement::MONTANT_NON_POSITIF))
~~~~~

## `test_un_centime_suffit_a_faire_une_part`

- **Ligne** : 37
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['mode' => 'carte_bancaire', 'montant' => 1, 'reference' => null], $part->enTableau())
~~~~~

## `test_la_reference_se_garde_sans_les_espaces_qui_l_entourent`

- **Ligne** : 48
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new PartDeReglement(ModePaiement::Cheque, 500, ' CHQ 123 '))` ; `(new PartDeReglement(ModePaiement::Cheque, 500, ' '))` ; `(new PartDeReglement(ModePaiement::Cheque, 500))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('CHQ 123', (new PartDeReglement(ModePaiement::Cheque, 500, ' CHQ 123 '))->reference)
2. $this->assertNull((new PartDeReglement(ModePaiement::Cheque, 500, ' '))->reference)
3. $this->assertNull((new PartDeReglement(ModePaiement::Cheque, 500))->reference)
~~~~~

## `test_la_reference_compte_cent_caracteres_au_plus`

- **Ligne** : 60
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new PartDeReglement(ModePaiement::Virement, 500, " {$centAccents} "))` ; `(new LogicException('La référence d\'une part ne dépasse pas 100 caractères.'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($centAccents, (new PartDeReglement(ModePaiement::Virement, 500, " {$centAccents} "))->reference)
2. $this->expectExceptionObject(new LogicException('La référence d\'une part ne dépasse pas 100 caractères.'))
~~~~~

## `test_le_total_additionne_chaque_part`

- **Ligne** : 71
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, PartDeReglement::total([]))
2. $this->assertSame(1234, PartDeReglement::total([new PartDeReglement(ModePaiement::Especes, 1000), new PartDeReglement(ModePaiement::CarteBancaire, 200), new PartDeReglement(ModePaiement::Cheque, 34),]))
~~~~~

## `test_chaque_mode_ne_regle_qu_une_part`

- **Ligne** : 81
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new LogicException('Chaque mode ne règle qu\'une part du règlement.'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectExceptionObject(new LogicException('Chaque mode ne règle qu\'une part du règlement.'))
~~~~~

## `test_les_numeros_des_bons_se_lisent_comme_la_recherche_d_un_bon`

- **Ligne** : 102
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['AV-LYON1-2026-000001', 'AV-ÉTÉ-2026-000002'], PartDeReglement::numerosDesBons(['premier' => ' av-lyon1-2026-000001 ', 'second' => 'av-été-2026-000002']),)
2. $this->assertSame([], PartDeReglement::numerosDesBons([]))
~~~~~

## `test_un_numero_de_bon_vide_est_refuse`

- **Ligne** : 111
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new LogicException('Saisissez le n° de chaque bon d\'avoir présenté.'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectExceptionObject(new LogicException('Saisissez le n° de chaque bon d\'avoir présenté.'))
~~~~~

## `test_un_meme_bon_ne_se_presente_qu_une_fois`

- **Ligne** : 122
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new LogicException(PartDeReglement::BON_EN_DOUBLE))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectExceptionObject(new LogicException(PartDeReglement::BON_EN_DOUBLE))
~~~~~
