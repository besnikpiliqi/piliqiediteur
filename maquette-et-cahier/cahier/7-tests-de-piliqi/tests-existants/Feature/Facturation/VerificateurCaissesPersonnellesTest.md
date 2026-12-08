# `tests/Feature/Facturation/VerificateurCaissesPersonnellesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (15)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 58 ; sorts : adapter 15

## `test_un_vendeur_sans_cloture_personnelle_apparait_en_attente`

- **Ligne** : 50
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacturePour($vendeur, $client, $produit)` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertTrue($vendeursEnAttente->contains('id', $vendeur->id))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_n_ouvre_pas_la_caisse`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create(['suivi_stock' => false])->id, 'quantite' => 1]])` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertTrue(app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte('2026-10-09')->isEmpty())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ayant_ferme_sa_caisse_napparait_plus`

- **Ligne** : 84
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacturePour($vendeur, $client, $produit)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertFalse($vendeursEnAttente->contains('id', $vendeur->id))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_vendeur_avec_une_vente_non_fermee_apparait`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacturePour($vendeurOuvert, $client, $produit)` ; `$this->emettreFacturePour($vendeurFerme, $client, $produit)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeurFerme, $vendeurFerme)` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($vendeursEnAttente->contains('id', $vendeurOuvert->id))
2. $this->assertFalse($vendeursEnAttente->contains('id', $vendeurFerme->id))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_apres_minuit_a_paris_ouvre_la_caisse_du_lendemain`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::enUtc('2026-07-14 22:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacturePour($vendeur, $client, $produit)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($verificateur->vendeursAvecCaisseOuverte('2026-07-14')->isEmpty())
2. $this->assertTrue($verificateur->vendeursAvecCaisseOuverte('2026-07-15')->contains('id', $vendeur->id))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_derniere_seconde_de_la_journee_en_est_et_minuit_est_du_lendemain`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 23:59:59'))` ; `$this->travelTo(self::aParis('2026-10-10 00:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacturePour($tardif, $client, $produit)` ; `$this->emettreFacturePour($matinal, $client, $produit)` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([$tardif->id], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte('2026-10-09')->pluck('id')->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_vendeur_en_attente_sans_aucune_vente_ce_jour_la`

- **Ligne** : 171
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertTrue($vendeursEnAttente->isEmpty())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_dune_journee_anterieure_est_rattrapee_par_une_fermeture_plus_tardive`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacturePour($vendeur, $client, $produit)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertFalse($vendeursEnAttente->contains('id', $vendeur->id))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_corrigee_par_un_avoir_laisse_la_caisse_ouverte_jusqua_sa_fermeture`

- **Ligne** : 215
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreFacturePour($vendeur, $client, $produit)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $venteCorrigee->lignes->firstOrFail()->id, 'quantite' => 1], ], 'Erreur de saisie')` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($verificateur->vendeursAvecCaisseOuverte('2026-10-08')->contains('id', $vendeur->id))
2. $this->assertFalse($verificateur->vendeursAvecCaisseOuverte('2026-10-08')->contains('id', $vendeur->id))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_emis_apres_une_fermeture_laisse_la_caisse_ouverte_jusqua_la_suivante`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `$this->emettreFacturePour($vendeur, $client, $produit)` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `app(EmettreFactureAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($verificateur->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->contains('id', $vendeur->id))
2. $this->assertFalse($verificateur->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->contains('id', $vendeur->id))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_encaissement_du_jour_non_ferme_laisse_la_caisse_du_vendeur_ouverte`

- **Ligne** : 271
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreUnTicketPour($collegue, Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($collegue, $collegue)` ; `$this->encaisser($facture, 12, Calendrier::deParis()->aujourdhui())` ; `->handle($vendeur, $vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([$vendeur->id], $vendeursEnAttente->pluck('id')->all())
2. $this->assertTrue($verificateur->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->isEmpty())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_du_jour_rouvre_la_caisse_du_vendeur_du_paiement`

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreUnTicketPour($vendeur, Client::factory()->create())` ; `$this->encaisser($facture, 12, Calendrier::deParis()->aujourdhui())` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $paiement, 'Chèque sans provision')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([$vendeur->id], $vendeursEnAttente->pluck('id')->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_encaissement_compte_dans_la_journee_ou_il_est_recu`

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client` ; aides : `vendeurDeLaPremiereHeure()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->emettreUnTicketPour($collegue, Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($collegue, $collegue)` ; `$this->encaisser($facture, 12, '2026-10-08')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($avantHier->isEmpty())
2. $this->assertSame([$vendeur->id], $hier->pluck('id')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_caisses_de_plusieurs_magasins_se_lisent_d_un_coup_chacune_a_sa_journee`

- **Ligne** : 352
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasinSitue()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 09:00:00'))` ; `$this->travelTo($instant)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->emettreUnTicketPour($vendeur, Client::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
3. $this->assertSame([$paris->id => ['Jeanne'], $martinique->id => ['Luc'], $vide->id => []], $noms($verificateur->vendeursAvecCaisseOuverteDans([$paris->id => [$paris, '2026-10-09'], $martinique->id => [$martinique, '2026-10-09'], $vide->id => [$vide, '2026-10-09']])),)
4. $this->assertSame([$paris->id => ['Jeanne', 'Paul'], $martinique->id => ['Luc']], $noms($verificateur->vendeursAvecCaisseOuverteDans([$paris->id => [$paris, '2026-10-10'], $martinique->id => [$martinique, '2026-10-09']])),)
5. $this->assertSame([$martinique->id => []], $noms($verificateur->vendeursAvecCaisseOuverteDans([$martinique->id => [$martinique, '2026-10-08']])))
6. $this->assertSame([], $verificateur->vendeursAvecCaisseOuverteDans([]))
7. $this->assertSame([], DB::getQueryLog(), 'Sans magasin, aucune requête : elle ne serait filtrée par aucun magasin.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_encaissements_de_plusieurs_magasins_se_lisent_d_un_coup`

- **Ligne** : 389
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($encaisseur)`.
- **Geste** : `app(TenantContext::class)` ; `$this->emettreUnTicketPour($vendeur, Client::factory()->create())` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `$this->encaisser($ticket, 12, '2026-10-09')` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$paris->id => ['Encaisseur de Paris'], $lyon->id => ['Encaisseur de Lyon']], array_map(fn ($vendeurs): array => $vendeurs->pluck('name')->all(), app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverteDans([$paris->id => [$paris, '2026-10-09'], $lyon->id => [$lyon, '2026-10-09']])),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
