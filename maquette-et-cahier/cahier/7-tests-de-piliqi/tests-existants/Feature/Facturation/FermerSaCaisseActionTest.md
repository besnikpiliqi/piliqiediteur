# `tests/Feature/Facturation/FermerSaCaisseActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (15)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 88 ; sorts : adapter 15

## `test_la_base_refuse_de_reecrire_ou_de_supprimer_un_releve_de_caisse_et_ses_liaisons`

- **Ligne** : 74
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; aides : `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($vendeur, $client)` ; `app(EnregistrerPaiementAction::class)` ; `->handle($vendeur, $client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '120.00', 'recu_le' => '2026-10-09'], [['facture_id' => $v…` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `app(TenantContext::class)` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' =…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $releves()->update(['magasin_id' => $ailleurs->id])), QueryException::class, 'clotures_caisse_personnelles : table en ajout seul, modification refusée')
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $releves()->update(['total_ttc' => '0.00', 'reste_du' => '0.00'])), QueryException::class, 'clotures_caisse_personnelles : table en ajout seul, modification refusée')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $releves()->delete()), QueryException::class, 'clotures_caisse_personnelles : table en ajout seul, suppression refusée')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clotures_caisse_personnelles_factures')->where('facture_id', $vente->id)->delete()), QueryException::class, 'clotures_caisse_personnelles_factures : table en ajout seul, suppression refusée')
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clotures_caisse_personnelles_paiements')->where('cloture_caisse_personnelle_id', $releve->id)->update(['cloture_caisse_personnelle_id' => $releve->id])), QueryException::class, 'clotures_caisse_personnelles_paiements : table en ajout seul, modification refusée')
6. $this->fail("La clé {$contrainte} accepte cette écriture.") ⟵ FermerSaCaisseActionTest::assertRefuseeParLaContrainte()
7. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ FermerSaCaisseActionTest::assertRefuseeParLaContrainte()
8. $this->assertStringContainsString("\"{$contrainte}\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ FermerSaCaisseActionTest::assertRefuseeParLaContrainte()
9. $this->assertRefuseeParLaContrainte(fn () => DB::table('clotures_caisse_personnelles_factures')->insert(['magasin_id' => $this->magasin->id, 'facture_id' => $venteDAilleurs->id, 'cloture_caisse_personnelle_id' => $releve->id]), 'ccp_factures_facture_foreign')
10. $this->assertSame($avant, $this->instantaneDesTables(...$tables))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_agrege_toutes_les_ventes_du_vendeur_depuis_le_debut_de_la_journee`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($vendeur, $client, 120)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $cloture->nombre_ventes)
2. $this->assertSame('120.00', $cloture->total_ttc)
3. $this->assertSame($vendeur->id, $cloture->vendeur_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_releve_part_de_la_plus_ancienne_vente_qu_il_compte`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-07 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($vendeur, $client, 120)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $cloture->nombre_ventes)
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant(self::aParis('2026-10-07 18:00:00'), $cloture->periode_debut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_releve_part_du_plus_ancien_paiement_qu_il_compte`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-07 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : `$this->actingAs($this->vendeurDeLaPremiereHeure($this->magasin))` ; `$this->actingAs($vendeur)`.
- **Geste** : `$this->emettreUnDocument(Client::factory()->create(), 45)` ; `$this->encaisser($factureDUnCollegue, ModePaiement::Especes, 45)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([0, ['especes' => '45.00']], [$cloture->nombre_ventes, $cloture->fresh()->encaissements])
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant(self::aParis('2026-10-07 18:00:00'), $cloture->periode_debut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_vente_ni_fermeture_le_releve_part_du_debut_de_la_journee`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, $cloture->nombre_ventes)
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant(self::aParis('2026-10-08 00:00:00'), $cloture->periode_debut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_releve_suivant_part_de_la_fermeture_precedente`

- **Ligne** : 183
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `$this->emettreFacturePour($vendeur, $client, 120)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $cloture->nombre_ventes)
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant(self::aParis('2026-10-08 09:00:00'), $cloture->periode_debut)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_seconde_fermeture_ne_reprend_que_les_ventes_depuis_la_premiere`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($vendeur, $client, 120)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `$this->emettreFacturePour($vendeur, $client, 60)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(1, $premiere->nombre_ventes)
2. $this->assertSame(0, $seconde->nombre_ventes)
3. $this->assertSame('0.00', $seconde->total_ttc)
4. $this->assertSame(1, $troisieme->nombre_ventes)
5. $this->assertSame('60.00', $troisieme->total_ttc)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ne_touche_pas_aux_ventes_dun_autre_vendeur`

- **Ligne** : 220
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($vendeurA, $client, 120)` ; `$this->emettreFacturePour($vendeurB, $client, 240)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeurA, $vendeurA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(1, $clotureA->nombre_ventes)
2. $this->assertSame('120.00', $clotureA->total_ttc)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_naffecte_jamais_les_factures_elles_memes`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($vendeur, $client, 120)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertNull($facture->cloture_caisse_id, 'Un relevé personnel ne doit jamais marquer une facture comme déjà agrégée pour la clôture officielle.')
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_emis_apres_une_fermeture_est_compte_par_la_suivante`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `$this->emettreFacturePour($vendeur, $client, 120)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(1, $premiere->nombre_ventes)
2. $this->assertSame('120.00', $premiere->total_ttc)
3. $this->assertSame(1, $seconde->nombre_ventes)
4. $this->assertSame('60.00', $seconde->total_ttc)
5. $this->assertSame([$brouillon->id], $seconde->factures()->pluck('factures.id')->all())
6. $this->assertSame(0, $troisieme->nombre_ventes, 'Une vente déjà comptée ne doit jamais l\'être une seconde fois.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_corrigee_par_un_avoir_avant_la_fermeture_reste_dans_le_ttc_vendu`

- **Ligne** : 285
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacturePour($vendeur, $client, 120)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteCorrigee->lignes->firstOrFail()->id, 'quantite' => 1], ], 'Erreur de saisie')` ; `$this->emettreFacturePour($vendeur, $client, 60)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, $avoir->creditEnCentimes())
2. $this->assertSame(2, $cloture->nombre_ventes)
3. $this->assertSame(['180.00', [], '120.00', '60.00'], [$cloture->total_ttc, $cloture->encaissements, $cloture->credit_avoir, $cloture->reste_du])
4. $this->assertContains($venteCorrigee->id, $cloture->factures()->pluck('factures.id')->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_releve_separe_le_vendu_les_encaissements_le_credit_d_avoir_et_le_reste_du`

- **Ligne** : 314
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Client (professionnel)` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->vendreAuComptoir($martin, 30)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $martin, [['ligne_facture_id' => $ticketRepris->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `$this->emettreUnDocument(Client::factory()->create(['nom' => 'Durand']), 45)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `$this->vendreAuComptoir($martin, 60)` ; `$this->emettreUnDocument(Client::factory()->professionnel()->create(), 120)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(3000, $martin->soldeCrediteurEnCentimes())
2. $this->assertSame(2, $cloture->nombre_ventes)
3. $this->assertSame(['150.00', '30.00', '180.00'], [$cloture->total_ht, $cloture->total_tva, $cloture->total_ttc])
4. $this->assertSame(['especes' => '30.00', 'carte_bancaire' => '45.00'], $cloture->fresh()->encaissements)
5. $this->assertSame(7500, $cloture->fresh()->totalEncaisseEnCentimes())
6. $this->assertSame(['30.00', '120.00'], [$cloture->credit_avoir, $cloture->reste_du])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fermeture_d_office_d_une_caisse_deja_fermee_ne_note_rien`

- **Ligne** : 342
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->emettreUnDocument(Client::factory()->create(), 45)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `$this->emettreUnDocument(Client::factory()->create(), 30)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertNull(app(FermerSaCaisseAction::class)->fermerDOffice($vendeur, now()))
2. $this->assertSame(1, ClotureCaissePersonnelle::query()->count())
3. $this->assertSame([ModeFermetureCaisse::Automatique, 1, '30.00'], [$doffice?->mode_fermeture, $doffice?->nombre_ventes, $doffice?->total_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_seconde_fermeture_immediate_est_a_zero_dans_chaque_rubrique`

- **Ligne** : 358
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->emettreUnDocument(Client::factory()->create(), 45)` ; `$this->encaisser($ticket, ModePaiement::Especes, 45)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([0, '0.00', [], '0.00', '0.00'], [$seconde->nombre_ventes, $seconde->total_ttc, $seconde->fresh()->encaissements, $seconde->credit_avoir, $seconde->reste_du])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_erreur_contre_passee_par_le_proprietaire_revient_dans_le_releve_du_vendeur`

- **Ligne** : 379
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client (professionnel)` ; aides : `vendeurDeLaPremiereHeure()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)` ; `$this->actingAs($proprietaire)` ; `$this->actingAs($autreVendeur)`.
- **Geste** : `$this->emettreUnDocument(Client::factory()->professionnel()->create(), 120)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `$this->encaisser($facture, ModePaiement::Especes, 100)` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $erreur, 'Montant erroné')` ; `$this->encaisser($facture, ModePaiement::Especes, 10)` ; `$this->encaisser($facture, ModePaiement::Cheque, 20)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['especes' => '10.00'], $releveDuVendeur->fresh()->encaissements)
2. $this->assertSame(3, $releveDuVendeur->paiements()->count())
3. $this->assertFalse($proprietaire->can('fermer', ClotureCaissePersonnelle::class))
4. $this->assertThrows(fn () => app(FermerSaCaisseAction::class)->handle($proprietaire, $proprietaire), AuthorizationException::class, LecteurDesDroits::REFUS)
5. $this->assertSame(0, ClotureCaissePersonnelle::query()->where('vendeur_id', $proprietaire->id)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
