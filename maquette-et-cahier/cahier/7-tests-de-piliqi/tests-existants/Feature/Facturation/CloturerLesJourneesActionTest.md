# `tests/Feature/Facturation/CloturerLesJourneesActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (12)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 57 ; sorts : adapter 12

## `test_un_magasin_qui_n_a_jamais_vendu_n_a_aucune_journee_a_cloturer`

- **Ligne** : 69
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($clotures->isEmpty())
2. $this->assertSame(0, ClotureCaisse::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_cloture_dans_l_ordre_chaque_journee_depuis_la_premiere_vente`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['2026-10-07', 'Z-MABOUT-2026-000001', 1, '12.00'], ['2026-10-08', 'Z-MABOUT-2026-000002', 0, '0.00'], ['2026-10-09', 'Z-MABOUT-2026-000003', 0, '0.00']], $clotures->map(fn (ClotureCaisse $cloture): array => [$cloture->date_cloture, $cloture->numero, $cloture->nombre_ventes, $cloture->total_ttc])->all(),)
2. $this->assertSame($clotures->first()->id, $venteDu7->fresh()->cloture_caisse_id)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_reprend_au_lendemain_de_la_derniere_journee_cloturee`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, '2026-10-05')` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['2026-10-06', '2026-10-07', '2026-10-08'], $journees->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_journees_a_cloturer_ne_sont_que_celles_des_periodes_d_activite`

- **Ligne** : 120
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `(new PeriodeActivite)` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['2026-10-05', '2026-10-06', '2026-10-08', '2026-10-09'], $clotures->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
2. $this->assertTrue(app(CloturerLesJourneesAction::class)->journeesEnAttente(Calendrier::deParis()->aujourdhui())->isEmpty())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_z_inconnu_du_registre_arrete_la_cloture_au_lieu_de_la_desorganiser`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 00:00:30'))` ; `$this->travelTo(self::aParis('2026-10-09 00:00:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parLeSysteme($magasin, '2026-10-08'), LogicException::class, $refus)
2. $this->assertSame(['2026-10-05', '2026-10-07'], ClotureCaisse::query()->orderBy('date_cloture')->get()->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
3. Log::shouldHaveReceived('critical')->once()
4. $this->assertSame([['controle' => 'cloture', 'message' => $refus, 'cloture_id' => DB::table('clotures_caisse')->where('numero', $numero)->value('id'), 'numero' => $numero]], EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Evenement->value)->where('type', '90')->get()->map(fn (EnregistrementFiscal $anomalie): array => $anomalie->contenuSigne()['donnees']['details'])->all(),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_precedente_d_une_cloture_est_celle_du_registre`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 00:00:30'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerLesJourneesAction::class)` ; `$this->retirerLeDeclencheur('clotures_caisse', 'clotures_caisse_ajout_seul_update')` ; `DB::table('clotures_caisse')` ; `(new PeriodeActivite)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['especes', 1, 0, 1200], [$reouverture->encaissementsParMode()[0]['mode'], $reouverture->encaissementsParMode()[0]['paiements'], $reouverture->encaissementsParMode()[0]['contre_passations'], $reouverture->encaissementsParMode()[0]['montant']])
2. $this->assertSame(1200, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Evenement->value)->where('type', '50')->orderByDesc('sequence')->first()?->contenuSigne()['donnees']['details']['encaissements']['especes'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_erreur_arrete_le_magasin_a_sa_journee_puis_la_cloture_reprend_a_cette_journee`

- **Ligne** : 202
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parLeSysteme($magasin, Calendrier::deParis()->aujourdhui()), RuntimeException::class, 'Panne du serveur de base de données.')
2. $this->assertSame(['2026-10-05', '2026-10-06'], ClotureCaisse::query()->orderBy('date_cloture')->get()->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
3. $this->assertSame(['2026-10-07', '2026-10-08'], $reprise->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_erreur_a_une_journee_du_bouton_laisse_cloturees_les_precedentes_et_la_demande_repetee_reprend_a_cette_journee`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parUnePersonne(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui(), $jeton), RuntimeException::class, 'Panne du serveur de base de données.')
2. $this->assertSame(['2026-10-05', '2026-10-06'], $journees())
3. $this->assertSame(['2026-10-07', '2026-10-08'], $reprise['clotures']->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
4. $this->assertSame([$reprise['clotures']->last()->id], $repetee['clotures']->map(fn (ClotureCaisse $cloture): int => $cloture->id)->all())
5. $this->assertSame(['2026-10-05', '2026-10-06', '2026-10-07', '2026-10-08'], $journees())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_refuse_un_instant_a_la_place_du_jour`

- **Ligne** : 272
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parLeSysteme($magasin, $instant), LogicException::class, "« {$instant} » n'est pas une journée : une journée s'écrit AAAA-MM-JJ.")
2. $this->assertSame(0, ClotureCaisse::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_refuse_de_cloturer_un_autre_magasin_que_le_magasin_actif`

- **Ligne** : 288
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parLeSysteme($autreMagasin, Calendrier::deParis()->aujourdhui()), LogicException::class, 'Les journées d\'un magasin ne se clôturent que depuis ce magasin.')
2. $this->assertSame(0, ClotureCaisse::withoutGlobalScopes()->count())
3. $this->assertTrue(app(CloturerLesJourneesAction::class)->parLeSysteme($magasin, Calendrier::deParis()->aujourdhui())->isEmpty())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_sans_journee_a_cloturer_ne_cloture_ni_ne_ferme_rien`

- **Ligne** : 304
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[], []], [$resultat['clotures']->all(), $resultat['caisses_fermees']->all()])
2. $this->assertSame(0, ClotureCaisse::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_echec_de_la_fermeture_d_office_des_caisses_ne_defait_aucune_cloture`

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreUnTicket()` ; `(new RuntimeException('Panne du serveur de base de données.'))` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $fermeture->shouldReceive('handle')->once()->andThrow(new RuntimeException('Panne du serveur de base de données.'))
2. $this->assertSame(['2026-10-08'], $resultat['clotures']->map(fn (ClotureCaisse $cloture): string => $cloture->date_cloture)->all())
3. $this->assertSame([], $resultat['caisses_fermees']->all())
4. $this->assertSame(['2026-10-08'], ClotureCaisse::query()->pluck('date_cloture')->all())
5. Exceptions::assertReported(fn (RuntimeException $panne): bool => $panne->getMessage() === 'Panne du serveur de base de données.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
