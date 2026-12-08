# `tests/Feature/Integrations/InpiRneTest.php`

- **Sort du fichier** : garder
- **Module** : 2 (8)
- **Objet** : Registre national des entreprises (INPI), vérification de la société.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 33 ; sorts : garder 8

## `test_les_dirigeants_et_le_siege_se_lisent_avec_le_jeton_de_l_editeur`

- **Ligne** : 39
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `JETON`.
- **Geste** : `(new AdressePostale('SOCIETE FICTIVE', '12 RUE DES LILAS', 'BATIMENT B', '69003', 'LYON', AdressePostale::SOURCE_RNE), $rne->adresseDuSiege('00000001…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertEquals([new RepresentantRne('DUPONT', 'MARTIN', ['Jeanne', 'Marie'], '1980-01', 'Président', true, null, '2020-01-01'), new RepresentantRne('HOLDING MARTIN', null, [], null, 'Directeur général', true, '000000117', '2021-06-15'), new RepresentantRne('DURAND', null, ['Sophie'], '1970-02', 'Rôle 71', false, null, null),], $rne->representants('000000018'))
2. $this->assertEquals(new AdressePostale('SOCIETE FICTIVE', '12 RUE DES LILAS', 'BATIMENT B', '69003', 'LYON', AdressePostale::SOURCE_RNE), $rne->adresseDuSiege('000000018'))
3. Http::assertSentCount(3)
4. Http::assertSent(fn (Request $requete): bool => $requete->url() === self::URL.'/sso/login' && $requete['username'] === 'editeur@example.test' && $requete['password'] === 'mot-de-passe-des-tests')
5. Http::assertSent(fn (Request $requete): bool => $requete->url() === self::URL.'/companies/000000018' && $requete->hasHeader('Authorization', 'Bearer '.self::JETON))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_entrepreneur_individuel_est_le_seul_dirigeant_de_son_entreprise`

- **Ligne** : 58
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `JETON`.
- **Geste** : `(new InpiRne)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertEquals([new RepresentantRne('BERNARD', null, ['Luc'], '1990-03', 'Entrepreneur individuel', true, null, null)], (new InpiRne)->representants('000000026'),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_inconnu_du_registre_ne_rend_rien`

- **Ligne** : 73
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `JETON`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([[], null], [$rne->representants('000000018'), $rne->adresseDuSiege('000000018')])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_jeton_refuse_une_reponse_illisible_ou_des_identifiants_absents_rendent_le_registre_indisponible`

- **Ligne** : 89
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `JETON`.
- **Geste** : `(new InpiRne)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $rne->representants($siren), RneIndisponibleException::class)
2. Sleep::assertSequence([Sleep::for(500)->milliseconds()])
3. $this->assertThrows(fn () => (new InpiRne)->representants('000000018'), RneIndisponibleException::class)
4. $this->assertThrows(fn () => (new InpiRne)->representants('000000059'), RneIndisponibleException::class)
5. Http::assertNotSent(fn (Request $requete): bool => str_ends_with($requete->url(), '/companies/000000059'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identite_d_une_societe_se_lit_dans_la_formalite`

- **Ligne** : 120
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `JETON`.
- **Geste** : `( new IdentiteRne('SOCIETE FICTIVE', '5710', '15000.00', 'EUR', false, 'RCS Lyon', new AdressePostale('SOCIETE FICTIVE', '12 RUE DES LILAS', 'BATIMEN…` ; `(new InpiRne)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertEquals(new IdentiteRne('SOCIETE FICTIVE', '5710', '15000.00', 'EUR', false, 'RCS Lyon', new AdressePostale('SOCIETE FICTIVE', '12 RUE DES LILAS', 'BATIMENT B', '69003', 'LYON', AdressePostale::SOURCE_RNE)), (new InpiRne)->identite('000000018'),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_champ_d_identite_absent_reste_vide_sans_rendre_la_reponse_illisible`

- **Ligne** : 142
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `JETON`.
- **Geste** : `(new InpiRne)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['SOCIETE FICTIVE', null, null, null, null, null], [$identite->denomination, $identite->categorieJuridique, $identite->capital, $identite->deviseCapital, $identite->capitalVariable, $identite->immatriculation])
2. $this->assertNotNull($identite->adresseDuSiege)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_le_lieu_du_registre_l_immatriculation_reste_nulle`

- **Ligne** : 165
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `JETON`.
- **Geste** : `(new InpiRne)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['SOCIETE FICTIVE', '5710', '15000.00', null], [$identite->denomination, $identite->categorieJuridique, $identite->capital, $identite->immatriculation])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_inconnu_du_registre_n_a_pas_d_identite`

- **Ligne** : 182
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `JETON`.
- **Geste** : `(new InpiRne)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertNull((new InpiRne)->identite('000000018'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
