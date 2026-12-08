# `tests/Feature/Calendrier/HorodatageEnUtcTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (16)
- **Objet** : Instants en UTC, fuseau de la base, tâches planifiées, règles du calendrier.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 74 ; sorts : adapter 2, garder 14

## `test_un_instant_enregistre_au_premier_passage_de_l_heure_repetee_se_relit_au_meme_instant`

- **Ligne** : 74
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : préparation : DataProvider ; fabriques : `Societe` ; horloge : `$this->travelTo($premierPassage)` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HorodatageEnUtcTest::jetonMotDePasseOublie() → TestCase::ouvrirUneSociete()
2. $this->assertSame($premierPassage->getTimestamp(), $relu->getTimestamp())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_horloge_figee_au_premier_passage_de_l_heure_repetee_garde_son_instant`

- **Ligne** : 92
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : `$this->travelTo($premierPassage)` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([$premierPassage->getTimestamp(), $premierPassage->getTimestamp()], [now()->getTimestamp(), CarbonImmutable::now()->getTimestamp()])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_compare_les_instants_des_deux_passages_dans_leur_ordre`

- **Ligne** : 105
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([$avant->id], DemandeInscription::query()->where('expire_le', '<', self::enUtc('2026-10-25 01:00:00'))->pluck('id')->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_instant_s_ecrit_en_utc_quel_que_soit_le_fuseau_de_la_date_donnee`

- **Ligne** : 116
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DateTimeImmutable('2026-10-09T13:00:00+05:00'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([$enBase, $enBase], DemandeInscription::query()->whereKey([$deParis->id, $aPlusCinq->id])->orderBy('id')->pluck('expire_le')->map(fn (CarbonImmutable $instant): string => Instant::enBase($instant))->all())
2. $this->assertSame([$enBase, $enBase], DB::table('demandes_inscription')->orderBy('id')->pluck('expire_le')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_chaine_est_refusee_pour_un_instant`

- **Ligne** : 127
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new DemandeInscription)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => (new DemandeInscription)->forceFill(['expire_le' => '2026-10-09T08:00:00Z']), InvalidArgumentException::class, "L'instant expire_le s'écrit avec une date qui porte son fuseau, jamais avec une chaîne.")
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_texte_lu_en_base_qui_n_est_pas_un_instant_exact_est_refuse`

- **Ligne** : 139
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame($enBase, Instant::enBase(Instant::depuisLaBase($enBase)))
2. $this->assertTrue(Instant::depuisLaBase($enBase)->equalTo($instant))
3. $this->assertThrows(fn () => Instant::depuisLaBase($texte), InvalidArgumentException::class, "« {$texte} » n'est pas un instant en base « AAAA-MM-JJ HH:MM:SS ».")
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_jour_civil_s_ecrit_et_se_relit_tel_quel_et_refuse_un_objet_date`

- **Ligne** : 156
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['2026-10-25', '2026-10-25'], [$paiement->recu_le, $paiement->getAttributes()['recu_le']])
2. $this->assertThrows(fn () => $paiement->forceFill(['recu_le' => Calendrier::deParis()->heureMurale('2026-10-25 10:00')]), InvalidArgumentException::class, "Le jour recu_le s'écrit « AAAA-MM-JJ », jamais avec une date qui porte une heure.")
3. $this->assertThrows(fn () => $paiement->forceFill(['recu_le' => '2026-10-25T00']), InvalidArgumentException::class)
4. $this->assertThrows(fn () => $paiement->forceFill(['recu_le' => '2026-02-30']), InvalidArgumentException::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_date_liee_a_une_requete_est_comparee_en_utc`

- **Ligne** : 172
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('demandes_inscription')` ; `(new DateTimeZone('+05:00'))` ; `DB::select('select id from demandes_inscription where expire_le < ?', [$borneAParis])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([$demande->id], DemandeInscription::query()->where('expire_le', '<', $borneAParis)->pluck('id')->all())
2. $this->assertSame([$demande->id], DB::table('demandes_inscription')->where('expire_le', '<', $borneAParis)->pluck('id')->all())
3. $this->assertSame([$demande->id], array_map(static fn (object $ligne): int => (int) $ligne->id, DB::select('select id from demandes_inscription where expire_le < ?', [$borneAParis])))
4. $this->assertSame(Instant::enBase(self::enUtc('2026-10-25 01:10:00')), DB::table('demandes_inscription')->where('email', 'directe@exemple.fr')->value('expire_le'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_agregat_sur_un_instant_se_relit_en_utc`

- **Ligne** : 188
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(self::enUtc('2026-10-25 01:10:00')->getTimestamp(), Instant::depuisLaBase((string) DemandeInscription::query()->max('expire_le'))->getTimestamp())
2. $this->assertSame(self::enUtc('2026-10-25 00:50:00')->getTimestamp(), DemandeInscription::query()->selectRaw('min(expire_le) as premiere')->withCasts(['premiere' => Instant::class])->first()->premiere->getTimestamp())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_session_postgresql_est_en_utc`

- **Ligne** : 197
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::selectOne('show timezone')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('UTC', DB::selectOne('show timezone')->TimeZone)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_application_refuse_un_fuseau_autre_que_utc`

- **Ligne** : 206
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Socle/ConfigurationTest` · `test_application_en_utc_et_en_francais`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => Calendrier::exigerUnFuseauUtc(), LogicException::class)
2. $this->assertThrows(fn () => Calendrier::exigerUnFuseauUtc(), LogicException::class)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_colonnes_d_horodatage_ont_leur_cast_et_aucune_valeur_par_defaut`

- **Ligne** : 232
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $this->ecartsDuSchema())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_garde_du_schema_signale_une_colonne_d_instant_sans_cast`

- **Ligne** : 241
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['verifications_societe.expire_le : cast aucun, attendu '.Instant::class], $this->ecartsDuSchema(['verifications_societe' => $sansCast]))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_colonnes_et_les_fiches_affichent_les_instants_a_l_heure_de_paris`

- **Ligne** : 306
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([Calendrier::deParis()->fuseau(), Calendrier::deParis()->fuseau()], [TextColumn::make('envoye_le')->getTimezone(), TextEntry::make('envoye_le')->getTimezone()])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_panneau_d_un_magasin_d_outre_mer_affiche_ses_instants_a_son_heure`

- **Ligne** : 317
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSocieteSituee()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 20:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame(array_fill(0, 2, Calendrier::duTerritoire(Territoire::Martinique)->fuseau()), $fuseaux())
4. ->assertSee('16/11/2026')
5. ->assertDontSee('17/11/2026')
6. $this->assertSame(array_fill(0, 2, Calendrier::deParis()->fuseau()), $fuseaux())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_jour_s_affiche_tel_quel_dans_le_panneau_d_un_magasin_de_la_martinique`

- **Ligne** : 341
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Calendrier/ColonnesDeTempsTest` · `test_instants_en_timestamptz_et_jours_en_date`
- **Entrée à créer** : `tests/Feature/Calendrier/HorodatageEnUtcTest` · `test_un_jour_s_affiche_tel_quel_dans_le_panneau_d_un_etablissement_de_la_martinique` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Produit`, `Client (professionnel)` ; aides : `ouvrirUneSocieteSituee()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 20:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Virement->value, 'montant' => '10.00', 'recu_le' => '2026-11-16'], [['facture_id'…` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-11-16')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['2026-12-16', '2026-11-16', '2026-11-16'], [$facture->date_echeance, $paiement->recu_le, $cloture->date_cloture])
4. ->assertTableColumnFormattedStateSet('date_echeance', '16/12/2026', $facture)
5. ->assertSee('16/12/2026')
6. ->assertDontSee('15/12/2026')
7. ->assertTableColumnFormattedStateSet('date_cloture', '16/11/2026', $cloture)
8. ->assertSee('16/11/2026')
9. ->assertDontSee('15/11/2026')
10. ->assertTableColumnFormattedStateSet('recu_le', '16/11/2026', $paiement)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
