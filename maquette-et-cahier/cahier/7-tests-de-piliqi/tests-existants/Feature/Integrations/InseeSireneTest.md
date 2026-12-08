# `tests/Feature/Integrations/InseeSireneTest.php`

- **Sort du fichier** : garder
- **Module** : 1 (9)
- **Objet** : Services extérieurs du socle (répertoire Sirene, boîte de test des e-mails).
- **Tests** : 9 ; **assertions** (développées dans les aides) : 46 ; sorts : garder 9

## `test_l_unite_et_l_etablissement_se_lisent_avec_la_cle_de_l_editeur`

- **Ligne** : 39
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : `(new UniteSirene('000000018', true, 'SOCIETE FICTIVE', '5710', '00012', false, null, null), $repertoire->unite('000000018'))` ; `(new EtablissementSirene('00000001800012', '000000018', false, '7 B RUE DES LILAS', 'BATIMENT C', '69003', '69383', 'LYON', false, 'LES LILAS', true)…` ; `(new EtablissementSirene('00000001800020', '000000018', true, 'DU PORT', null, '13002', null, 'MARSEILLE', false, null, false), $repertoire->etabliss…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertEquals(new UniteSirene('000000018', true, 'SOCIETE FICTIVE', '5710', '00012', false, null, null), $repertoire->unite('000000018'))
2. $this->assertEquals(new EtablissementSirene('00000001800012', '000000018', false, '7 B RUE DES LILAS', 'BATIMENT C', '69003', '69383', 'LYON', false, 'LES LILAS', true), $repertoire->etablissement('00000001800012'))
3. $this->assertEquals(new EtablissementSirene('00000001800020', '000000018', true, 'DU PORT', null, '13002', null, 'MARSEILLE', false, null, false), $repertoire->etablissement('00000001800020'))
4. Http::assertSentCount(3)
5. Http::assertSent(fn (Request $requete): bool => $requete->url() === self::URL.'/siren/000000018' && $requete->hasHeader('X-INSEE-Api-Key-Integration', self::CLE))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_entrepreneur_individuel_et_la_diffusion_partielle_se_lisent`

- **Ligne** : 89
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_adresse_du_repertoire_hors_diffusion_partielle`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : `(new UniteSirene('000000026', true, 'JEANNE DUPONT', '1000', '00015', false, null, null), $repertoire->unite('000000026'))` ; `(new UniteSirene('000000034', true, null, '5710', '00010', true, null, null), $repertoire->unite('000000034'))` ; `(new EtablissementSirene('00000003400010', '000000034', true, null, null, null, '97209', 'FORT-DE-FRANCE', true, null, false), $repertoire->etablisse…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertEquals(new UniteSirene('000000026', true, 'JEANNE DUPONT', '1000', '00015', false, null, null), $repertoire->unite('000000026'))
2. $this->assertEquals(new UniteSirene('000000034', true, null, '5710', '00010', true, null, null), $repertoire->unite('000000034'))
3. $this->assertEquals(new EtablissementSirene('00000003400010', '000000034', true, null, null, null, '97209', 'FORT-DE-FRANCE', true, null, false), $repertoire->etablissement('00000003400010'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_activite_principale_et_sa_nomenclature_se_lisent_dans_la_periode_en_cours`

- **Ligne** : 119
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_premier_etablissement_principal_et_periode_si_la_societe_est_validee`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['69.20Z', 'NAFRev2'], [$cabinet?->activitePrincipale, $cabinet?->nomenclatureActivite])
2. $this->assertSame([true, null, null], [$sansActivite?->active, $sansActivite?->activitePrincipale, $sansActivite?->nomenclatureActivite])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_etablissements_actifs_d_une_entreprise_se_lisent_par_une_recherche`

- **Ligne** : 152
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-10-17 00:30:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : `(new InseeSirene)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertTrue($liste->complete)
2. $this->assertEquals([new EtablissementSirene('00000001800012', '000000018', true, '3 RUE DU PORT', null, '13002', '13202', 'MARSEILLE', false, null, true), new EtablissementSirene('00000001800038', '000000018', true, '3 RUE DU PORT', null, '13002', '13202', 'MARSEILLE', false, 'COMPTOIR DU PORT', false),], $liste->etablissements)
3. Http::assertSent(function (Request $requete): bool { parse_str((string) parse_url($requete->url(), PHP_URL_QUERY), $parametres); return str_starts_with($requete->url(), self::URL.'/siret?') && $requete->hasHeader('X-INSEE-Api-Key-Integration', self::CLE) && $parametres === ['q' => 'siren:000000018 AND periode(etatAdministratifEtablissement:A)', 'date' => '2026-10-17', 'nombre' => (string) InseeSirene::ETABLISSEMENTS_PAR_RECHERCHE]; })
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_recherche_vide_partielle_ou_illisible_se_lit_sans_rien_inventer`

- **Ligne** : 194
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_adresse_du_repertoire_hors_diffusion_partielle`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame([[], true], [$vide->etablissements, $vide->complete])
2. $this->assertSame([['00000002600011'], false], [array_map(fn (EtablissementSirene $etablissement): string => $etablissement->siret, $partielle->etablissements), $partielle->complete])
3. $this->assertThrows(fn () => $repertoire->etablissementsActifs('000000034'), SireneIndisponibleException::class)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_inconnu_du_repertoire_ne_rend_rien`

- **Ligne** : 214
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_inconnu_au_repertoire`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([null, null], [$repertoire->unite('000000018'), $repertoire->etablissement('00000001800012')])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_mal_forme_est_refuse_avant_toute_requete`

- **Ligne** : 242
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_invalide`
- **Données de départ** : préparation : setUp, DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : `(new InseeSirene)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => (new InseeSirene)->{$methode}($numero), InvalidArgumentException::class)
2. Http::assertNothingSent()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_erreur_une_reponse_illisible_ou_une_cle_absente_rendent_le_repertoire_indisponible`

- **Ligne** : 255
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertThrows(fn () => $repertoire->unite('000000018'), SireneIndisponibleException::class)
2. $this->assertThrows(fn () => $repertoire->unite('000000026'), SireneIndisponibleException::class)
3. $this->assertThrows(fn () => $repertoire->etablissement('00000001800012'), SireneIndisponibleException::class)
4. $this->assertThrows(fn () => $repertoire->unite('000000034'), SireneIndisponibleException::class)
5. Sleep::assertSequence([Sleep::for(500)->milliseconds()])
6. $this->assertThrows(fn () => $repertoire->unite('000000042'), SireneIndisponibleException::class)
7. Http::assertNotSent(fn (Request $requete): bool => str_ends_with($requete->url(), '/siren/000000042'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_dela_de_trente_requetes_par_minute_le_repertoire_n_est_plus_appele`

- **Ligne** : 281
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_inconnu_au_repertoire`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `URL`, `CLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => $repertoire->unite('000000018'), SireneIndisponibleException::class)
2. Http::assertSentCount(InseeSirene::REQUETES_PAR_MINUTE)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
