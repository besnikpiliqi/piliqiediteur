# `tests/Feature/Facturation/AppliquerAvoirsDisponiblesActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (6)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 40 ; sorts : adapter 6

## `test_un_credit_suffisant_couvre_integralement_une_nouvelle_facture`

- **Ligne** : 82
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreEnCaisse($client, $produit, 1)` ; `$this->emettreAvoirPourClient($client, $premiereFacture, 1)` ; `$this->emettreFacture($client, $produit, 1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(6000, $client->soldeCrediteurEnCentimes())
2. $this->assertSame(StatutFacture::Payee, $nouvelleFacture->statut)
3. $this->assertSame(0, $nouvelleFacture->montantRestantEnCentimes())
4. $this->assertSame(6000, $nouvelleFacture->montantCrediteParAvoirEnCentimes())
5. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_credit_partiel_laisse_un_solde_restant_a_payer_normalement`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreEnCaisse($client, $produitRetourne, 1)` ; `$this->emettreAvoirPourClient($client, $premiereFacture, 1)` ; `$this->emettreFacture($client, $produitPlusCher, 1)` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, [ 'mode_paiement' => ModePaiement::Especes->value, 'montant' => 30, 'recu_le' => Calendrier::deParis()->aujourdhui(…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(StatutFacture::PartiellementPayee, $nouvelleFacture->statut)
2. $this->assertSame(3000, $nouvelleFacture->montantCrediteParAvoirEnCentimes())
3. $this->assertSame(3000, $nouvelleFacture->montantRestantEnCentimes())
4. $this->assertSame(0, $client->soldeCrediteurEnCentimes())
5. $this->assertSame(StatutFacture::Payee, $nouvelleFacture->fresh()->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_plusieurs_avoirs_se_consomment_du_plus_ancien_au_plus_recent`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-06 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 11:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreEnCaisse($client, $produitRetourne, 1)` ; `$this->emettreAvoirPourClient($client, $factureA, 1)` ; `$this->emettreAvoirPourClient($client, $factureB, 1)` ; `$this->emettreFacture($client, $produitNouvelAchat, 1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(StatutFacture::Payee, $nouvelleFacture->statut)
2. $this->assertSame(1800, $nouvelleFacture->montantCrediteParAvoirEnCentimes())
3. $this->assertSame(0, $avoirAncien->fresh()->creditEnCentimes())
4. $this->assertSame(600, $avoirRecent->fresh()->creditEnCentimes())
5. $this->assertSame(600, $client->soldeCrediteurEnCentimes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_avoir_disponible_le_statut_de_la_facture_nest_pas_modifie`

- **Ligne** : 170
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreFacture($client, $produit, 1)` ; `app(CalculateurLigne::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(StatutFacture::Emise, $facture->statut)
2. $this->assertSame(0, $facture->montantCrediteParAvoirEnCentimes())
3. $this->assertSame(app(CalculateurLigne::class)->enCentiemes($facture->total_ttc), $facture->montantRestantEnCentimes())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_dun_client_ne_sapplique_jamais_a_un_autre_client`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreEnCaisse($clientA, $produit, 1)` ; `$this->emettreAvoirPourClient($clientA, $factureA, 1)` ; `$this->emettreFacture($clientB, $produit, 1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(6000, $clientA->soldeCrediteurEnCentimes())
2. $this->assertSame(StatutFacture::Emise, $factureB->statut)
3. $this->assertSame(0, $factureB->montantCrediteParAvoirEnCentimes())
4. $this->assertSame(6000, $clientA->soldeCrediteurEnCentimes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_comptoir_naccumule_et_napplique_jamais_de_credit`

- **Ligne** : 213
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Magasin`, `User`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->vendreEnCaisse($clientComptoir, $produit, 1)` ; `$this->emettreAvoirPourClient($clientComptoir, $premiereFacture, 1)` ; `$this->emettreFacture($clientComptoir, $produit, 1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($clientComptoir->estComptoir())
3. $this->assertSame(0, $clientComptoir->soldeCrediteurEnCentimes())
4. $this->assertSame(StatutFacture::Emise, $nouvelleFacture->statut)
5. $this->assertSame(0, $nouvelleFacture->montantCrediteParAvoirEnCentimes())
6. $this->assertSame(0, $clientComptoir->soldeCrediteurEnCentimes())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
