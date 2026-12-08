# `tests/Feature/SemisAchatDUnMoisAVenirTest.php`

- **Sort du fichier** : retirer
- **Module** : tests généraux (1)
- **Objet** : Semis d'un poste de développement : supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6).
- **Tests** : 1 ; **assertions** (développées dans les aides) : 7 ; sorts : retirer 1

## `test_le_semis_pose_un_achat_date_d_un_mois_a_venir_a_toute_date`

- **Ligne** : 51
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : `$this->travelTo(self::aParis(sprintf('2026-11-%02d 10:00:00', $quantieme)))` ; comptes : ceux des aides, ou aucun ; constantes lues : `PRODUIT`.
- **Geste** : `$this->artisan('db:seed')`.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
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
