# `tests/Feature/Facturation/TypeClientFigeTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (6)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 40 ; sorts : adapter 6

## `test_un_ticket_reste_le_ticket_de_son_client_d_origine_quand_la_fiche_devient_professionnelle`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(['TK-MABOUT-2026-000001', '100.00', '20.00', '120.00'], [$ticket->numero, $ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
2. $this->assertSame(['Ticket de caisse', 'ticket-TK-MABOUT-2026-000001.pdf', false], [$ticket->libelleDocument(), app(FacturePdfGenerator::class)->nomFichier($ticket), $ticket->relevantDeLeInvoicing()])
3. $this->assertStringStartsWith("Sauf erreur de notre part, le ticket de caisse TK-MABOUT-2026-000001 d'un montant de 120,00 € TTC, arrivé à échéance le 08/11/2026, n'est pas entièrement réglé : il reste 120,00 € à payer.", $ticket->messageDeRelance(),)
4. $this->assertStringContainsString('<strong>Jean Ancien</strong>', $pdf)
5. $this->assertStringNotContainsString('Marc Nouveau', $pdf)
6. $this->assertStringNotContainsString('111222333', $pdf)
7. $this->assertSame([1, '120.00'], [$cloture->nombre_ventes, $cloture->total_ttc])
8. $this->assertSame($cloture->id, $ticket->fresh()->cloture_caisse_id)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_garde_le_siren_fige_de_son_client_redevenu_particulier`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['FAC-MABOUT-2026-000001', 'Facture', 'facture-FAC-MABOUT-2026-000001.pdf', true], [$facture->numero, $facture->libelleDocument(), app(FacturePdfGenerator::class)->nomFichier($facture), $facture->relevantDeLeInvoicing()])
2. $this->assertSame([TypeClient::Professionnel, 'Atelier Durand', '100000009', '10000000900017'], [$facture->type_client, $facture->client_nom, $facture->client_siren, $facture->client_siret])
3. $this->assertStringContainsString('SIREN : 100000009', $this->rendu($facture))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_dont_le_client_a_change_de_type_ne_s_emet_qu_une_fois_reenregistre`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (professionnel)`, `Client` ; aides : `magasin()`, `uneLigneA120Euros()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, $lignes)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $client->fresh(), $lignes)` ; `->handle(self::auteur(), $reenregistre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), LogicException::class, "Ce client est devenu {$nouveauType} depuis l'enregistrement du brouillon : ouvrez-le et enregistrez-le de nouveau.",)
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero, $brouillon->fresh()->client_nom])
3. $this->assertDatabaseCount('sequences_documents', 0)
4. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente->value)->count())
5. $this->assertSame($numeroApresReenregistrement, app(EmettreFactureAction::class)->handle(self::auteur(), $reenregistre)->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_sur_le_ticket_garde_le_type_et_l_identite_du_client_du_ticket`

- **Ligne** : 170
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `clientSigne()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 19:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $magasin, Calendrier::deParis()->aujourdhui())` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client->fresh(), [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['AV-MABOUT-2026-000001', TypeClient::Particulier, 'Jean Ancien', null, '120.00'], [$avoir->numero, $avoir->type_client, $avoir->client_nom, $avoir->client_siren, $avoir->total_ttc])
2. $this->assertSame(['type_client' => 'particulier', 'nom' => 'Jean Ancien', 'siren' => null], Arr::only($this->clientSigne($avoir), ['type_client', 'nom', 'siren']),)
3. $this->assertSame([0, 1, '-120.00'], [$cloture->nombre_ventes, $cloture->nombre_avoirs, $cloture->total_ttc])
4. $this->assertSame($cloture->id, $avoir->fresh()->cloture_caisse_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_d_une_facture_garde_les_identifiants_du_professionnel_redevenu_particulier`

- **Ligne** : 197
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `clientSigne()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client->fresh(), [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]])` ; `app(AvoirPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame([null, null, null], [$client->fresh()->siren, $client->fresh()->siret, $client->fresh()->numero_tva])
2. $this->assertSame(['AV-MABOUT-2026-000001', TypeClient::Professionnel, 'Atelier Durand', '100000009', '10000000900017', 'FR88100000009', '120.00'], [$avoir->numero, $avoir->type_client, $avoir->client_nom, $avoir->client_siren, $avoir->client_siret, $avoir->client_numero_tva, $avoir->total_ttc],)
3. $this->assertSame(['type_client' => 'professionnel', 'nom' => 'Atelier Durand', 'siren' => '100000009', 'siret' => '10000000900017', 'numero_tva' => 'FR88100000009'], Arr::only($this->clientSigne($avoir), ['type_client', 'nom', 'siren', 'siret', 'numero_tva']),)
4. $this->assertStringContainsString('SIREN : 100000009', $pdf)
5. $this->assertStringContainsString('SIRET : 10000000900017', $pdf)
6. $this->assertStringContainsString('N° TVA : FR88100000009', $pdf)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_de_plusieurs_factures_prend_le_client_de_la_derniere_emise`

- **Ligne** : 228
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `uneLigneA120Euros()` ; horloge : `$this->travelTo(self::aParis('2026-10-08 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, $this->uneLigneA120Euros())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $emiseEnPremier)` ; `->handle(self::auteur(), $emiseEnDernier)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client->fresh(), [ ['ligne_facture_id' => $emiseEnPremier->lignes->sole()->id, 'quantite' => 1], ['ligne_facture_id' => $em…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['FAC-MABOUT-2026-000001', 'FAC-MABOUT-2026-000002'], [$emiseEnPremier->numero, $emiseEnDernier->numero])
2. $this->assertSame(['Atelier Durand et Fils', '18 avenue Jean Jaurès', '69007', 'Lyon', '100000009', '240.00'], [$avoir->client_nom, $avoir->client_adresse, $avoir->client_code_postal, $avoir->client_ville, $avoir->client_siren, $avoir->total_ttc],)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
