# `tests/Feature/Calendrier/HeureLocaleTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (13)
- **Objet** : Calendrier de chaque établissement et contenu signé.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 141 ; sorts : adapter 13

## `test_un_magasin_de_la_martinique_vend_a_20_heures_au_jour_local_et_cloture_a_minuit_local`

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : aides : `magasin()`, `membre()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 18:30'))` ; `$this->travelTo(self::enUtc('2026-11-16 23:00:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 20:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 23:59:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(12, $paul)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)` ; `$this->vendre(30, $paul)` ; `app(FacturePdfGenerator::class)` ; `Livewire::test(ViewFacture::class, ['record' => $deuxieme->getRouteKey()])` ; `Livewire::test(CreateAvoir::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (22) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. $this->assertSame([0, 0], [ClotureCaisse::query()->count(), ClotureCaissePersonnelle::query()->count()])
5. $this->assertSame(['2026-11-16', 'TK-FDF1-2026-000002'], [$magasin->calendrier()->jourDe($deuxieme->date_emission), $deuxieme->numero])
6. $this->assertStringContainsString('Émise le 16/11/2026', app(FacturePdfGenerator::class)->html($deuxieme->load('client', 'lignes', 'magasin')))
7. ->assertSee('16/11/2026')
8. ->assertDontSee('17/11/2026')
9. ->assertSee('ticket '.$deuxieme->numero.' du 16/11/2026 à 20 h 00')
10. ->assertSuccessful()
11. $this->assertSame(['2026-11-16', 'Z-FDF1-2026-000001', 3], [$cloture->date_cloture, $cloture->numero, $cloture->nombre_ventes])
12. $this->assertSame(array_fill(0, 3, $cloture->id), [$premier->fresh()->cloture_caisse_id, $deuxieme->fresh()->cloture_caisse_id, $troisieme->fresh()->cloture_caisse_id])
13. $this->assertSame([ModeFermetureCaisse::Automatique, 3], [$releve->mode_fermeture, $releve->nombre_ventes])
14. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
15. $this->assertMemeInstant(self::enUtc('2026-11-17 03:59:59'), $releve->jusqu_au)
16. ->assertTableColumnFormattedStateSet('jusqu_au', '16/11/2026 23:59', $releve)
17. $this->assertSame(['2026-11-17', null], [$magasin->calendrier()->jourDe($lendemain->date_emission), $lendemain->fresh()->cloture_caisse_id])
18. ->expectsOutputToContain('Intégrité de la caisse sécurisée vérifiée : aucune anomalie.') ⟵ HeureLocaleTest::assertLeVerificateurNeSignaleRien()
19. ->assertSuccessful() ⟵ HeureLocaleTest::assertLeVerificateurNeSignaleRien()
20. $this->assertLeVerificateurNeSignaleRien()
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_de_la_martinique_refuse_toute_vente_apres_sa_cloture_jusqu_a_minuit_local`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 18:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 21:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 23:30'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-17 00:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(12)` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-11-16')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $this->vendre(12), LogicException::class, 'La journée du 16/11/2026 est clôturée : les ventes reprennent demain.')
4. $this->assertSame('2026-11-17', $magasin->calendrier()->jourDe($this->vendre(12)->date_emission))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_de_la_reunion_numerote_sur_la_nouvelle_annee_des_minuit_local`

- **Ligne** : 158
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `ouvrirUnAutreMagasinSitue()` ; horloge : `$this->travelTo(self::enUtc('2026-12-31 19:59:30'))` ; `$this->travelTo(self::enUtc('2026-12-31 20:00:00'))` ; `$this->travelTo(self::enUtc('2026-12-31 20:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($reunion)` ; `$this->vendre(21.70)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `$this->emettreUneFacture(Client::factory()->professionnel()->create(['delai_paiement_jours' => 30]), 21.70)` ; `$this->emettreUneFacture(Client::factory()->professionnel()->create(['delai_paiement_jours' => 30]), 24)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertSame(['TK-RUN1-2026-000001', '2026-12-31'], [$ticket->numero, $reunion->calendrier()->jourDe($ticket->date_emission)])
5. ->assertSuccessful()
6. $this->assertSame(['2026-12-31', 'Z-RUN1-2026-000001', 1], [$cloture->date_cloture, $cloture->numero, $cloture->nombre_ventes])
7. $this->assertSame(['FAC-RUN1-2027-000001', '2027-01-01', '2027-01-31'], [$facture->numero, $reunion->calendrier()->jourDe($facture->date_emission), $facture->date_echeance])
8. $this->assertSame(['FAC-PAR1-2026-000001', '2026-12-31', '2027-01-30'], [$deParis->numero, $paris->calendrier()->jourDe($deParis->date_emission), $deParis->date_echeance])
9. ->expectsOutputToContain('Intégrité de la caisse sécurisée vérifiée : aucune anomalie.') ⟵ HeureLocaleTest::assertLeVerificateurNeSignaleRien()
10. ->assertSuccessful() ⟵ HeureLocaleTest::assertLeVerificateurNeSignaleRien()
11. $this->assertLeVerificateurNeSignaleRien()
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_du_31_decembre_a_21_heures_en_guadeloupe_reste_dans_l_annee_qui_finit`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : aides : `magasin()`, `validerUnAchat()` ; horloge : `$this->travelTo(self::enUtc('2027-01-01 01:00:00'))` ; `$this->travelTo(self::enUtc('2027-01-01 03:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(21.70)` ; `$this->validerUnAchat()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['TK-PTP1-2026-000001', '2026-12-31', 'FA-PTP1-2026-000001'], [$ticket->numero, $magasin->calendrier()->jourDe($ticket->date_emission), $achat->numero])
4. $this->assertSame('FA-PTP1-2026-000002', $this->validerUnAchat()->numero)
5. ->expectsOutputToContain('Intégrité de la caisse sécurisée vérifiée : aucune anomalie.') ⟵ HeureLocaleTest::assertLeVerificateurNeSignaleRien()
6. ->assertSuccessful() ⟵ HeureLocaleTest::assertLeVerificateurNeSignaleRien()
7. $this->assertLeVerificateurNeSignaleRien()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_avec_un_magasin_a_paris_et_un_en_guadeloupe_suit_deux_calendriers`

- **Ligne** : 209
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `magasin()`, `ouvrirUnAutreMagasinSitue()` ; horloge : `$this->travelTo(self::enUtc('2026-07-14 21:30:00'))` ; `$this->travelTo(self::enUtc('2026-07-14 22:00:00'))` ; `$this->travelTo(self::enUtc('2026-07-14 23:30:00'))` ; `$this->travelTo(self::enUtc('2026-07-15 04:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->vendre($prixTtc)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(EReportingDesParticuliers::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. ->assertSuccessful()
5. $this->assertSame([['2026-07-14'], []], [$this->journeesCloturees($paris), $this->journeesCloturees($guadeloupe)])
6. $this->assertSame(['2026-07-15', '2026-07-14'], [$paris->calendrier()->jourDe($parisNuit->date_emission), $guadeloupe->calendrier()->jourDe($guadeloupeNuit->date_emission)])
7. ->assertSuccessful()
8. $this->assertSame([['2026-07-14'], ['2026-07-14']], [$this->journeesCloturees($paris), $this->journeesCloturees($guadeloupe)])
9. $this->assertSame([[$clotureDeParis->id, null], [$clotureDeLaGuadeloupe->id, $clotureDeLaGuadeloupe->id]], [app(TenantContext::class)->runAs($paris, fn (): array => [$parisSoir->fresh()->cloture_caisse_id, $parisNuit->fresh()->cloture_caisse_id]), app(TenantContext::class)->runAs($guadeloupe, fn (): array => [$guadeloupeSoir->fresh()->cloture_caisse_id, $guadeloupeNuit->fresh()->cloture_caisse_id]),],)
10. $this->assertSame(['TK-PAR1-2026-000001', 'TK-PAR1-2026-000002', 'TK-PTP1-2026-000001', 'TK-PTP1-2026-000002', 'Z-PAR1-2026-000001', 'Z-PTP1-2026-000001'], [$parisSoir->numero, $parisNuit->numero, $guadeloupeSoir->numero, $guadeloupeNuit->numero, $clotureDeParis->numero, $clotureDeLaGuadeloupe->numero],)
11. $this->assertSame([['2026-07-14', 1000], ['2026-07-14', 3000]], [[$apercuDeParis->journee, $apercuDeParis->totalHt()], [$apercuDeLaGuadeloupe->journee, $apercuDeLaGuadeloupe->totalHt()]])
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echeance_le_retard_et_les_relances_suivent_le_jour_local`

- **Ligne** : 260
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureLocaleTest` · `test_l_echeance_le_retard_et_les_relances_suivent_le_jour_local` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `ouvrirUnAutreMagasinSitue()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 20:00'))` ; `$this->travelTo(self::enUtc('2026-12-17 00:15:00'))` ; `$this->travelTo(self::enUtc('2026-12-17 04:15:00'))` ; `$this->travelTo(self::enUtc('2026-12-17 13:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->emettreUneFacture(Client::factory()->professionnel()->create(['delai_paiement_jours' => 30, 'email' => strtolower($magasin->code).'@exemple.fr…` ; `$this->artisan('app:marquer-factures-en-retard')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (19) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
5. $this->assertSame('2026-12-16', $facture->date_echeance)
6. ->assertSuccessful()
7. $this->assertSame(StatutFacture::Emise, app(TenantContext::class)->runAs($premier, fn (): StatutFacture => $facture->fresh()->statut))
8. ->assertSuccessful()
9. $this->assertSame(StatutFacture::EnRetard, app(TenantContext::class)->runAs($premier, fn (): StatutFacture => $facture->fresh()->statut))
10. ->assertSuccessful() ⟵ HeureLocaleTest::relancerA()
11. $this->assertSame([[], [], []], $this->relancesDe($facture, $deLaDeuxieme, $deLaTroisieme))
12. ->assertSuccessful() ⟵ HeureLocaleTest::relancerA()
13. $this->assertSame([[1], [], []], $this->relancesDe($facture, $deLaDeuxieme, $deLaTroisieme))
14. ->assertSuccessful() ⟵ HeureLocaleTest::relancerA()
15. $this->assertSame([[1], [1], []], $this->relancesDe($facture, $deLaDeuxieme, $deLaTroisieme))
16. ->assertSuccessful() ⟵ HeureLocaleTest::relancerA()
17. $this->assertSame([[1], [1], []], $this->relancesDe($facture, $deLaDeuxieme, $deLaTroisieme))
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_expire_le_lendemain_de_sa_validite_au_jour_local`

- **Ligne** : 302
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Entrée à créer** : `tests/Feature/Calendrier/HeureLocaleTest` · `test_un_devis_expire_le_lendemain_de_sa_validite_au_jour_local` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `ouvrirUnAutreMagasinSitue()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; `$this->travelTo(self::enUtc('2026-12-31 20:30:00'))` ; `$this->travelTo(self::enUtc('2027-01-01 04:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle( self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit(21.70)->…` ; `app(CreerDevisAction::class)` ; `->handle( self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit(21.70)->id, 'quantite' => 1]], ['date_validite' => '2026-12-3…` ; `$this->artisan('app:expirer-devis')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. ->assertSuccessful()
5. $this->assertSame([StatutDevis::Expire, StatutDevis::Envoye], $statuts($deLaReunion, $deLaGuadeloupe))
6. ->assertSuccessful()
7. $this->assertSame([StatutDevis::Expire, StatutDevis::Expire], $statuts($deLaReunion, $deLaGuadeloupe))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglement_recu_le_jour_local_est_accepte_et_le_lendemain_local_refuse`

- **Ligne** : 332
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `ouvrirUnAutreMagasinSitue()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-07-14 10:00:00'))` ; `$this->travelTo(self::enUtc('2026-07-14 21:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->emettreUneFacture(Client::factory()->professionnel()->create(), 21.70)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $facture->client, [ 'mode_paiement' => ModePaiement::Virement->value, 'montant' => '10.00', 'recu_le' => '2026-07-15', ], [[…` ; `Livewire::test(CreatePaiement::class)` ; `->fillForm(['recu_le' => Calendrier::ajouterJours($jour, 1)])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertSame('2026-07-15', $payer($deLaReunion)()->recu_le)
5. $this->assertThrows($payer($deLaMartinique), LogicException::class, 'Un paiement ne peut pas être reçu à une date future.')
6. ->assertFormSet(['recu_le' => $jour])
7. ->assertHasFormErrors(['recu_le' => 'before_or_equal'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_consultation_vies_et_le_delai_des_preuves_comptent_le_jour_local`

- **Ligne** : 368
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-10-12 10:00'))` ; `$this->travelTo(self::enUtc('2026-11-11 03:30:00'))` ; `$this->travelTo(self::enUtc('2026-11-11 04:30:00'))` ; `$this->travelTo(self::enUtc('2026-11-17 02:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneLivraisonIntracommunautaire($allemand, '2026-10-12')` ; `app(PreuvesRequises::class)` ; `$this->emettreUneLivraisonIntracommunautaire($allemand, '2026-11-16')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertStringEndsWith('attendue au plus tard le 10/11/2026', $attestation())
4. $this->assertStringEndsWith('attendue au plus tard le 10/11/2026 : délai dépassé', $attestation())
5. $this->assertSame([[$consultation->id], []], [ConsultationVies::query()->duJour($magasin->calendrier(), '2026-11-16')->whereKey($consultation->id)->pluck('id')->all(), ConsultationVies::query()->duJour($magasin->calendrier(), '2026-11-17')->whereKey($consultation->id)->pluck('id')->all()],)
6. $this->assertSame($consultation->id, $this->emettreUneLivraisonIntracommunautaire($allemand, '2026-11-16')->consultation_vies_id)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_journal_des_evenements_et_son_export_nomment_l_heure_du_territoire`

- **Ligne** : 400
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `magasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 06:30:00'))` ; `$this->travelTo(self::enUtc('2026-10-26 12:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ParametreDeConformite, ['parametre' => 'regime_…` ; `app(RegistreFiscal::class)` ; `Livewire::test(ListEnregistrementsFiscaux::class)` ; `->callAction('exporter_journal', ['du' => '2026-10-25', 'au' => '2026-10-26'])` ; `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. ->assertSee('Horodatage (heure de la Martinique)')
4. ->assertTableColumnFormattedStateSet('horodatage', '25/10/2026 02:30:00', $evenement)
5. $this->assertStringStartsWith("\u{FEFF}", $contenu) ⟵ HeureLocaleTest::lignesDuCsv()
6. $this->assertSame(['Horodatage (heure de la Martinique)', '25/10/2026 02:30:00', '20261025063000Z'], [$lignes[0][1], $ligneDeLEvenement[1], $ligneDeLEvenement[2]])
7. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
8. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
9. ->assertSee('Horodatage (heure de Paris)')
10. ->assertDontSee('heure de la Martinique')
11. $this->assertSame('Horodatage (heure de Paris)', ExporterJournalDesEvenementsAction::colonnes($paris->calendrier())[1])
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_apercus_le_dernier_achat_et_les_releves_comptent_le_jour_local`

- **Ligne** : 429
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : fabriques : `Client` ; aides : `magasin()`, `membre()`, `produit()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-30 21:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-30 22:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-30 23:30'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-12-01 00:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre(10.85, $paul)` ; `app(FermerSaCaisseAction::class)` ; `->handle($paul, $paul)` ; `$this->vendre(21.70)` ; `Livewire::test(FacturesApercu::class)` ; `Livewire::test(SelecteurDeClients::class)` ; `Livewire::test(ListClotureCaissePersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
4. $this->assertMemeInstant(self::aLHeureDe(Territoire::Martinique, '2026-11-30 00:00'), $releve->periode_debut)
5. ->assertSeeInOrder(['Ce mois-ci', '20,00 € HT', '21,70 € TTC · 1 facture'])
6. ->assertTableColumnFormattedStateSet('factures_max_date_emission', '30/11/2026', $client->getKey())
7. ->assertTableColumnFormattedStateSet('periode_debut', '30/11/2026 00:00', $releve)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_connexion_precedente_s_affiche_a_l_heure_du_compte`

- **Ligne** : 456
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`
- **Données de départ** : aides : `magasin()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 20:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-17 09:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(SuiviDesConnexions::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['Votre connexion précédente : le 16/11/2026 à 20:00', 'Votre connexion précédente : le 17/11/2026 à 01:00'], [$connexionPrecedente($vendeur->refresh()), $connexionPrecedente($proprietaire->refresh())],)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_listes_d_un_magasin_ne_relisent_pas_son_territoire_a_chaque_ligne`

- **Ligne** : 484
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2026-11-16 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreUneFacture(Client::factory()->professionnel()->create(), 21.70)` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ HeureLocaleTest::magasin() → TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame($pourUne, $this->lecturesDesMagasins(fn (): Testable => Livewire::test(ListFactures::class)->assertCountTableRecords(12)))
4. ->assertCountTableRecords(12)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
