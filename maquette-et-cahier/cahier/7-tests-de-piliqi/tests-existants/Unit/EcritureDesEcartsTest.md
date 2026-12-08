# `tests/Unit/EcritureDesEcartsTest.php`

- **Sort du fichier** : garder
- **Module** : 11 (13)
- **Objet** : Calculs et dessin des cartes du tableau de bord.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 39 ; sorts : garder 13

## `test_un_montant_s_ecrit_avec_l_espace_fine_entre_les_milliers_et_l_espace_insecable_avant_l_euro`

- **Ligne** : 27
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FINE`, `INSECABLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('15'.self::FINE.'928,61'.self::INSECABLE.'€', EcritureDesEcarts::euros(1592861))
2. $this->assertSame('0,00'.self::INSECABLE.'€', EcritureDesEcarts::euros(0))
3. $this->assertSame('0,05'.self::INSECABLE.'€', EcritureDesEcarts::euros(5))
4. $this->assertSame('1'.self::FINE.'000'.self::FINE.'000,00'.self::INSECABLE.'€', EcritureDesEcarts::euros(100000000))
5. $this->assertSame('999,99'.self::INSECABLE.'€', EcritureDesEcarts::euros(99999))
~~~~~

## `test_un_montant_negatif_s_ecrit_avec_le_signe_ascii_comme_la_maquette`

- **Ligne** : 36
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `INSECABLE`, `FINE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame('-0,05'.self::INSECABLE.'€', EcritureDesEcarts::euros(-5))
2. $this->assertSame('-1'.self::FINE.'234,56 €', EcritureDesEcarts::prix(-123456))
~~~~~

## `test_un_prix_unitaire_s_ecrit_avec_une_espace_ordinaire_avant_l_euro`

- **Ligne** : 42
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FINE`, `INSECABLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('19,54 €', EcritureDesEcarts::prix(1954))
2. $this->assertSame('1'.self::FINE.'234,56 €', EcritureDesEcarts::prix(123456))
3. $this->assertSame('0,00 €', EcritureDesEcarts::prix(0))
4. $this->assertStringNotContainsString(self::INSECABLE, EcritureDesEcarts::prix(1954))
~~~~~

## `test_un_montant_signe_prend_plus_moins_ou_rien`

- **Ligne** : 50
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `INSECABLE`, `MOINS`, `FINE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('+22,80'.self::INSECABLE.'€', EcritureDesEcarts::signe(2280))
2. $this->assertSame(self::MOINS.'4,57'.self::INSECABLE.'€', EcritureDesEcarts::signe(-457))
3. $this->assertSame('0,00'.self::INSECABLE.'€', EcritureDesEcarts::signe(0))
4. $this->assertSame('+1'.self::FINE.'000,00'.self::INSECABLE.'€', EcritureDesEcarts::signe(100000))
~~~~~

## `test_un_entier_a_l_espace_fine_entre_les_milliers`

- **Ligne** : 58
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FINE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('1'.self::FINE.'510', EcritureDesEcarts::entier(1510))
2. $this->assertSame('999', EcritureDesEcarts::entier(999))
3. $this->assertSame('0', EcritureDesEcarts::entier(0))
4. $this->assertSame('1'.self::FINE.'000'.self::FINE.'000', EcritureDesEcarts::entier(1000000))
5. $this->assertSame('-1'.self::FINE.'510', EcritureDesEcarts::entier(-1510))
~~~~~

## `test_un_montant_au_dela_des_entiers_surs_est_refuse`

- **Ligne** : 67
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FINE`, `INSECABLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame('90'.self::FINE.'071'.self::FINE.'992'.self::FINE.'547'.self::FINE.'409,91'.self::INSECABLE.'€', EcritureDesEcarts::euros(9007199254740991))
2. $this->fail('Un montant hors des entiers sûrs doit être refusé.')
~~~~~

## `test_le_pourcentage`

- **Ligne** : 125
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FINE`, `MOINS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, EcritureDesEcarts::pourcentage($ecart, $base))
~~~~~

## `test_l_espace_avant_le_pourcent_est_ordinaire`

- **Ligne** : 130
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame("+1,8\u{0020}%", EcritureDesEcarts::pourcentage(18, 1000))
~~~~~

## `test_un_nombre_a_virgule_s_ecrit_comme_javascript`

- **Ligne** : 168
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, EcritureDesEcarts::nombreCommeJavaScript($nombre))
~~~~~

## `test_une_graduation_s_ecrit_sans_milliers_ni_decimale`

- **Ligne** : 173
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOINS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame('+30 €', EcritureDesEcarts::graduation(30.0))
2. $this->assertSame(self::MOINS.'20 €', EcritureDesEcarts::graduation(-20.0))
3. $this->assertSame('0 €', EcritureDesEcarts::graduation(0.0))
4. $this->assertSame('0 €', EcritureDesEcarts::graduation(-0.0))
5. $this->assertSame('+1000 €', EcritureDesEcarts::graduation(1000.0))
6. $this->assertSame(self::MOINS.'20000 €', EcritureDesEcarts::graduation(-20000.0))
7. $this->assertSame('+100000 €', EcritureDesEcarts::graduation(100000.0))
~~~~~

## `test_les_caracteres_des_formats_sont_ceux_de_la_maquette`

- **Ligne** : 184
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FINE`, `INSECABLE`, `MOINS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('U+202F', 'U+'.strtoupper(dechex(mb_ord(self::FINE))))
2. $this->assertSame('U+00A0', 'U+'.str_pad(strtoupper(dechex(mb_ord(self::INSECABLE))), 4, '0', STR_PAD_LEFT))
3. $this->assertSame('U+2212', 'U+'.strtoupper(dechex(mb_ord(self::MOINS))))
4. $this->assertSame("\u{2212}1,85\u{00A0}€", EcritureDesEcarts::signe(-185))
5. $this->assertSame('8 × 19,54 €', '8 '."\u{00D7}".' '.EcritureDesEcarts::prix(1954))
~~~~~

## `test_le_nom_court_d_un_mois`

- **Ligne** : 215
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendu, Mois::nomCourt($mois))
~~~~~

## `test_le_nom_court_d_un_mois_illisible_est_refuse`

- **Ligne** : 220
- **Sort** : garder
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
~~~~~
