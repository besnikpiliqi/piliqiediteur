# `tests/Feature/SemisAchatDUnMoisAVenirTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (1)
- **Objet** : Semis d'un poste de développement : arrêté, son code reste tel quel (`CLAUDE.md`, point 6) ; ses tests ne tournent qu'à la main.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 7 ; sorts : adapter 1

## `test_le_semis_pose_un_achat_date_d_un_mois_a_venir_a_toute_date`

- **Ligne** : 51
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/OrganisationDesTestsTest` · `test_chaque_test_de_concurrence_dans_son_groupe`
- **Entrée à créer** : `tests/Feature/SemisAchatDUnMoisAVenirTest` · `test_le_semis_pose_un_achat_date_d_un_mois_a_venir_a_toute_date` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : `$this->travelTo(self::aParis(sprintf('2026-11-%02d 10:00:00', $quantieme)))` ; comptes : ceux des aides, ou aucun ; constantes lues : `PRODUIT`.
- **Geste** : `$this->artisan('db:seed')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. ->assertSuccessful()
2. $this->assertCount(2, $factures, 'La boule de Noël a ses deux factures d\'achat validées.')
3. $this->assertSame([Mois::decaler($moisDuSemis, -1).'-10', Mois::decaler($moisDuSemis, 1).'-10'], $factures->map(fn (object $facture): string => substr((string) $facture->date_facture, 0, 10))->all(), 'Une facture du mois précédent et une datée du mois qui suit le semis.',)
4. $this->assertLessThan($jourDuSemis, Calendrier::deParis()->jourDe(CarbonImmutable::parse((string) $facture->date_validation, 'UTC')), 'Chaque facture est validée avant le jour du semis, même un semis du 2.')
5. $this->assertGreaterThan(Calendrier::ajouterJours(Mois::decaler($moisDuSemis, 1).'-01', -1), substr((string) $factures->last()->date_facture, 0, 10), 'La seconde facture est datée d\'un mois à venir : après la fin du mois du semis, hors des 12 derniers mois.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
