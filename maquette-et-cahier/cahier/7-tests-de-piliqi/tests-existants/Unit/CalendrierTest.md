# `tests/Unit/CalendrierTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (23)
- **Objet** : Calendrier de chaque territoire.
- **Tests** : 23 ; **assertions** (développées dans les aides) : 44 ; sorts : adapter 1, garder 22

## `test_le_jour_de_paris_change_a_minuit_de_paris_en_ete_et_en_hiver`

- **Ligne** : 55
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable($instant))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($jour, Calendrier::deParis()->jourDe(new DateTimeImmutable($instant)))
~~~~~

## `test_l_annee_de_paris_change_a_minuit_de_paris_le_31_decembre`

- **Ligne** : 60
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable('2026-12-31T22:59:59Z'))` ; `(new DateTimeImmutable('2026-12-31T23:00:00Z'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['2026', '2027'], [$calendrier->anneeDe(new DateTimeImmutable('2026-12-31T22:59:59Z')), $calendrier->anneeDe(new DateTimeImmutable('2026-12-31T23:00:00Z')),])
~~~~~

## `test_les_bornes_d_un_jour_font_25_heures_le_25_octobre_et_23_heures_le_28_mars`

- **Ligne** : 74
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(self::horodatages('2026-10-24T22:00:00Z', '2026-10-25T23:00:00Z'), $bornes('2026-10-25'))
2. $this->assertSame(self::horodatages('2027-03-27T23:00:00Z', '2027-03-28T22:00:00Z'), $bornes('2027-03-28'))
3. $this->assertSame(self::horodatages('2026-07-14T22:00:00Z', '2026-07-15T22:00:00Z'), $bornes('2026-07-15'))
4. $this->assertSame([25 * 3600, 23 * 3600, 24 * 3600], array_map(static fn (string $jour): int => $bornes($jour)[1] - $bornes($jour)[0], ['2026-10-25', '2027-03-28', '2026-07-15']))
5. $this->assertSame(self::horodatages('2026-12-31T23:00:00Z'), [$calendrier->debutDuJour('2027-01-01')->getTimestamp()])
~~~~~

## `test_les_deux_passages_de_l_heure_repetee_ont_le_meme_jour_et_des_instants_distincts`

- **Ligne** : 90
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['2026-10-25', '2026-10-25'], [$calendrier->jourDe($premier), $calendrier->jourDe($second)])
2. $this->assertSame(['02:30', '02:30'], [$calendrier->afficher($premier, 'H:i'), $calendrier->afficher($second, 'H:i')])
3. $this->assertSame(3600, $second->getTimestamp() - $premier->getTimestamp())
~~~~~

## `test_une_heure_de_paris_inexistante_ou_repetee_est_refusee`

- **Ligne** : 125
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable((string) $instant))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->assertSame((new DateTimeImmutable((string) $instant))->getTimestamp(), Calendrier::deParis()->heureMurale($heure)->getTimestamp())
~~~~~

## `test_un_decalage_en_jours_garde_l_heure_de_paris_a_travers_un_changement_d_heure`

- **Ligne** : 140
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($calendrier->heureMurale('2026-11-19 10:00')->getTimestamp(), $expiration->getTimestamp())
2. $this->assertSame(721 * 3600, $expiration->getTimestamp() - $envoi->getTimestamp())
3. $this->assertSame($envoi->getTimestamp(), $calendrier->decaler($expiration, CarbonInterval::days(-30))->getTimestamp())
4. $this->assertSame($calendrier->heureMurale('2027-10-20 10:00')->getTimestamp(), $calendrier->decaler($envoi, CarbonInterval::years(1))->getTimestamp())
~~~~~

## `test_un_decalage_en_mois_ne_deborde_pas_en_fin_de_mois`

- **Ligne** : 152
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Entrée à créer** : `tests/Unit/CalendrierTest` · `test_un_decalage_en_mois_ne_deborde_pas_en_fin_de_mois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([$calendrier->heureMurale('2026-02-28 12:00')->getTimestamp(), $calendrier->heureMurale('2029-02-28 12:00')->getTimestamp(), $calendrier->heureMurale('2027-04-30 23:30')->getTimestamp()], [$calendrier->decalerEnMoisSansDebordement($calendrier->heureMurale('2026-01-31 12:00'), 1)->getTimestamp(), $calendrier->decalerEnMoisSansDebordement($calendrier->heureMurale('2028-02-29 12:00'), 12)->getTimestamp(), $calendrier->decalerEnMoisSansDebordement($calendrier->heureMurale('2026-10-31 23:30'), 6)->getTimestamp(),],)
~~~~~

## `test_l_affichage_et_l_iso8601_portent_l_heure_et_le_decalage_de_paris`

- **Ligne** : 171
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable('2026-07-14T22:30:00Z'), 'd/m/Y à H:i')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['25/10/2026 02:30', '2026-10-25T02:30:00+02:00', '25/10/2026 02:30', '2026-10-25T02:30:00+01:00', '15/07/2026 à 00:30'], [$calendrier->afficher($premier, 'd/m/Y H:i'), $calendrier->iso8601($premier), $calendrier->afficher($second, 'd/m/Y H:i'), $calendrier->iso8601($second), $calendrier->afficher(new DateTimeImmutable('2026-07-14T22:30:00Z'), 'd/m/Y à H:i'),],)
~~~~~

## `test_une_heure_repetee_porte_dans_un_journal_la_mention_de_l_heure_d_ete_ou_d_hiver`

- **Ligne** : 215
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable($instant), 'd/m/Y H:i:s')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([$texte.$mention, $texte], [$calendrier->afficherDansUnJournal(new DateTimeImmutable($instant), 'd/m/Y H:i:s'), $calendrier->afficher(new DateTimeImmutable($instant), 'd/m/Y H:i:s')],)
~~~~~

## `test_l_horodatage_signe_est_en_utc`

- **Ligne** : 225
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Entrée à créer** : `tests/Unit/CalendrierTest` · `test_l_horodatage_signe_est_en_utc` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable('2026-10-25T02:30:00+02:00'))` ; `(new DateTimeImmutable('2026-10-25T02:30:00+01:00'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['20261009080000Z', '20261025003000Z', '20261025013000Z'], [Calendrier::horodatageSigne(Calendrier::deParis()->heureMurale('2026-10-09 10:00')), Calendrier::horodatageSigne(new DateTimeImmutable('2026-10-25T02:30:00+02:00')), Calendrier::horodatageSigne(new DateTimeImmutable('2026-10-25T02:30:00+01:00')),],)
~~~~~

## `test_les_jours_s_ajoutent_et_se_comptent_en_jours_entiers`

- **Ligne** : 241
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Entrée à créer** : `tests/Unit/CalendrierTest` · `test_les_jours_s_ajoutent_et_se_comptent_en_jours_entiers` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : `CarbonImmutable::setTestNow(new CarbonImmutable('2026-07-14T22:30:00Z'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new CarbonImmutable('2026-07-14T22:30:00Z'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['2026-10-25', '2026-10-26', '2027-03-29', '2027-01-01', '2028-02-29'], [Calendrier::ajouterJours('2026-10-24', 1), Calendrier::ajouterJours('2026-10-25', 1), Calendrier::ajouterJours('2027-03-27', 2), Calendrier::ajouterJours('2026-12-31', 1), Calendrier::ajouterJours('2028-03-01', -1),],)
2. $this->assertSame([30, -30, 0, 365], [Calendrier::joursEntre('2026-10-09', '2026-11-08'), Calendrier::joursEntre('2026-11-08', '2026-10-09'), Calendrier::joursEntre('2026-10-25', '2026-10-25'), Calendrier::joursEntre('2026-03-01', '2027-03-01'),])
3. $this->assertSame(['2026-10-19', '2026-10-19', '2026-10-01', '2026-01-01', '2027-01-10', '2026-02-10', '25/10/2026'], [Calendrier::premierJourDeLaSemaine('2026-10-25'), Calendrier::premierJourDeLaSemaine('2026-10-19'), Calendrier::premierJourDuMois('2026-10-25'), Calendrier::premierJourDeLAnnee('2026-10-25'), Calendrier::jourDuMoisSuivant('2026-12-15', 10), Calendrier::jourDuMoisSuivant('2026-01-31', 10), Calendrier::afficherJour('2026-10-25', 'd/m/Y'),],)
4. $this->assertSame('2026-07-15', Calendrier::deParis()->aujourdhui())
~~~~~

## `test_un_jour_mal_forme_n_est_pas_un_jour_valide`

- **Ligne** : 297
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Entrée à créer** : `tests/Unit/CalendrierTest` · `test_un_jour_mal_forme_n_est_pas_un_jour_valide` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertNull(Calendrier::jourValide($jour))
2. $this->expectException(InvalidArgumentException::class)
~~~~~

## `test_un_jour_bien_forme_est_un_jour_valide`

- **Ligne** : 305
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Entrée à créer** : `tests/Unit/CalendrierTest` · `test_un_jour_bien_forme_est_un_jour_valide` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['2028-02-29', '2026-10-25'], [Calendrier::jourValide('2028-02-29'), Calendrier::jourValide('2026-10-25')])
~~~~~

## `test_chaque_territoire_a_son_fuseau`

- **Ligne** : 316
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['metropole' => 'Europe/Paris', 'corse' => 'Europe/Paris', 'guadeloupe' => 'America/Guadeloupe', 'martinique' => 'America/Martinique', 'guyane' => 'America/Cayenne', 'reunion' => 'Indian/Reunion', 'mayotte' => 'Indian/Mayotte',], array_combine(array_map(static fn (Territoire $territoire): string => $territoire->value, Territoire::cases()), array_map(static fn (Territoire $territoire): string => Calendrier::duTerritoire($territoire)->fuseau(), Territoire::cases()),),)
2. $this->assertSame(Calendrier::deParis()->fuseau(), Calendrier::duTerritoire(Territoire::Corse)->fuseau())
~~~~~

## `test_le_jour_et_l_annee_des_antilles_changent_a_minuit_des_antilles`

- **Ligne** : 341
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable('2026-11-17T03:59:59Z'))` ; `(new DateTimeImmutable('2026-11-17T04:00:00Z'))` ; `(new DateTimeImmutable('2027-01-01T03:59:59Z'))` ; `(new DateTimeImmutable('2027-01-01T04:00:00Z'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['2026-11-16', '2026-11-17'], [$martinique->jourDe(new DateTimeImmutable('2026-11-17T03:59:59Z')), $martinique->jourDe(new DateTimeImmutable('2026-11-17T04:00:00Z')),])
2. $this->assertSame(['2026', '2027', '2027'], [$guadeloupe->anneeDe(new DateTimeImmutable('2027-01-01T03:59:59Z')), $guadeloupe->anneeDe(new DateTimeImmutable('2027-01-01T04:00:00Z')), Calendrier::deParis()->anneeDe(new DateTimeImmutable('2027-01-01T03:59:59Z')),])
~~~~~

## `test_le_jour_et_l_annee_de_la_reunion_changent_a_minuit_de_la_reunion`

- **Ligne** : 361
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['2026-12-31', '2026', '2027-01-01', '2027', '2026-12-31'], [$reunion->jourDe($avant), $reunion->anneeDe($avant), $reunion->jourDe($apres), $reunion->anneeDe($apres), Calendrier::deParis()->jourDe($apres)],)
~~~~~

## `test_un_jour_outre_mer_dure_toujours_24_heures`

- **Ligne** : 377
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(self::horodatages('2026-10-25T04:00:00Z', '2026-10-26T04:00:00Z'), $bornes($martinique, '2026-10-25'))
2. $this->assertSame(self::horodatages('2027-03-28T04:00:00Z', '2027-03-29T04:00:00Z'), $bornes($martinique, '2027-03-28'))
3. $this->assertSame(self::horodatages('2026-10-24T20:00:00Z', '2026-10-25T20:00:00Z'), $bornes($reunion, '2026-10-25'))
4. $this->assertSame(self::horodatages('2027-03-27T20:00:00Z', '2027-03-28T20:00:00Z'), $bornes($reunion, '2027-03-28'))
~~~~~

## `test_aucune_heure_n_est_repetee_ni_sautee_outre_mer`

- **Ligne** : 394
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable('2026-10-25T06:30:00Z'), 'd/m/Y H:i:s')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(self::horodatages('2026-10-25T06:30:00Z', '2027-03-28T06:30:00Z'), [$martinique->heureMurale('2026-10-25 02:30')->getTimestamp(), $martinique->heureMurale('2027-03-28 02:30')->getTimestamp()],)
2. $this->assertSame('25/10/2026 02:30:00', $martinique->afficherDansUnJournal(new DateTimeImmutable('2026-10-25T06:30:00Z'), 'd/m/Y H:i:s'))
~~~~~

## `test_l_iso8601_porte_le_decalage_du_territoire`

- **Ligne** : 408
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable('2026-11-17T00:00:00Z'))` ; `(new DateTimeImmutable('2026-12-31T20:30:00Z'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['2026-11-16T20:00:00-04:00', '2027-01-01T00:30:00+04:00'], [Calendrier::duTerritoire(Territoire::Martinique)->iso8601(new DateTimeImmutable('2026-11-17T00:00:00Z')), Calendrier::duTerritoire(Territoire::Reunion)->iso8601(new DateTimeImmutable('2026-12-31T20:30:00Z')),],)
~~~~~

## `test_le_libelle_de_l_heure_nomme_le_territoire`

- **Ligne** : 419
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['heure de Paris', 'heure de Paris', 'heure de la Guadeloupe', 'heure de la Martinique', 'heure de la Guyane', 'heure de La Réunion', 'heure de Mayotte'], array_map(static fn (Territoire $territoire): string => Calendrier::duTerritoire($territoire)->libelleDeLHeure(), Territoire::cases()),)
~~~~~

## `test_l_affichage_hors_du_magasin_nomme_l_heure_sauf_a_paris`

- **Ligne** : 432
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['17/11/2026 01:00', '17/11/2026 01:00', '16/11/2026 20:00 (heure de la Martinique)', '17/11/2026 04:00 (heure de La Réunion)'], [Calendrier::deParis()->afficherHorsDuMagasin($instant, 'd/m/Y H:i'), Calendrier::duTerritoire(Territoire::Corse)->afficherHorsDuMagasin($instant, 'd/m/Y H:i'), Calendrier::duTerritoire(Territoire::Martinique)->afficherHorsDuMagasin($instant, 'd/m/Y H:i'), Calendrier::duTerritoire(Territoire::Reunion)->afficherHorsDuMagasin($instant, 'd/m/Y H:i'),],)
~~~~~

## `test_un_decalage_en_jours_outre_mer_garde_l_heure_locale`

- **Ligne** : 452
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($martinique->heureMurale('2026-11-19 10:00')->getTimestamp(), $expiration->getTimestamp())
2. $this->assertSame(720 * 3600, $expiration->getTimestamp() - $envoi->getTimestamp())
~~~~~

## `test_l_heure_murale_d_un_instant_est_celle_du_calendrier`

- **Ligne** : 466
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([9, 14, 17], [Calendrier::duTerritoire(Territoire::Martinique)->heureDe($instant), Calendrier::deParis()->heureDe($instant), Calendrier::duTerritoire(Territoire::Reunion)->heureDe($instant),])
~~~~~
