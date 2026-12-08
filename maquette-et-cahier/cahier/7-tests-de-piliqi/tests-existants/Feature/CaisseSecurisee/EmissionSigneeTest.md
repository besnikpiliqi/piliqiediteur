# `tests/Feature/CaisseSecurisee/EmissionSigneeTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (24)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 24 ; **assertions** (développées dans les aides) : 166 ; sorts : adapter 24

## `test_un_ticket_au_comptoir_signe_ses_lignes_sa_ventilation_son_emetteur_son_client_et_son_reglement`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `responsableDeTest()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `$this->encaisser($client, [[$cafe, 2], [$livre, 1]], ModePaiement::CarteBancaire, 'TRX-42')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['encaissement', 1, 'paiement'], ['vente', 1, 'ticket']], $this->registre())
2. $this->assertSame(['document' => ['numero' => 'TK-LYON1-2026-000001', 'date_emission' => '2026-10-09T10:15:30+02:00', 'client' => ['id' => $client->id, 'comptoir' => false, 'type_client' => 'particulier', 'nom' => 'Alice Martin', 'adresse' => '3 place du Marché', 'complement_adresse' => null, 'code_postal' => '75011', 'ville' => 'Paris', 'pays' => 'FR', 'siren' => null, 'siret' => null, 'numero_tva' => null, 'identifiant_etranger' => null, 'etabli_en_france' => true,], 'franchise_en_base' => false, 'nature_operation' => 'vente_france', 'livraison' => ['adresse' => null, 'complement' => null, 'code_postal' => null, 'ville' => null, 'pays' => null, 'transport_par' => null], 'date_operation' => ['debut' => null, 'fin' => null], 'consultation_vies_id' => null, 'cree_par' => $vendeur->id, 'devis_id' => null, 'facture_rectifiee_id' => null, 'devise' => 'EUR', 'date_echeance' => '2026-11-08', 'conditions_paiement' => null, 'notes' => null, 'lignes' => [['ordre' => 0, 'nature' => 'bien', 'produit_id' => $cafe->id, 'service_id' => null, 'reference' => 'CAF-250', 'description' => 'Café moulu 250 g', 'quantite' => 2, 'prix_unitaire_ht' => 10000000, 'prix_unitaire_ttc' => 1200, 'taux_tva' => 2000, 'taux_tva_du_prix' => 2000, 'remise' => 0, 'ht' => 2000, 'tva' => 400, 'ttc' => 2400], ['ordre' => 1, 'nature' => 'bien', 'produit_id' => $livre->id, 'service_id' => null, 'reference' => 'LIV-001', 'description' => 'Livre de recettes', 'quantite' => 1, 'prix_unitaire_ht' => 5213270, 'prix_unitaire_ttc' => 550, 'taux_tva' => 550, 'taux_tva_du_prix' => 550, 'remise' => 0, 'ht' => 521, 'tva' => 29, 'ttc' => 550],], 'ventilation' => [['taux' => 2000, 'ht' => 2000, 'tva' => 400, 'ttc' => 2400], ['taux' => 550, 'ht' => 521, 'tva' => 29, 'ttc' => 550],], 'totaux' => ['ht' => 2521, 'tva' => 429, 'ttc' => 2950],], 'contexte' => ['emetteur' => ['nom' => 'Boutique Lefèvre', 'raison_sociale' => 'Lefèvre et Fils', 'forme_juridique' => 'SARL', 'entrepreneur_individuel' => false, 'capital_social' => null, 'capital_variable' => false, 'siren' => '100000009', 'siret' => '10000000900017', 'immatriculation' => 'RCS Paris', 'numero_tva' => 'FR88100000009', 'adresse' => '12 rue des Lilas', 'complement_adresse' => null, 'code_postal' => '75011', 'ville' => 'Paris', 'pays' => 'FR', 'siege' => ['adresse' => '4 avenue Foch', 'complement_adresse' => null, 'code_postal' => '75016', 'ville' => 'Paris',], 'email' => 'contact@lefevre.test', 'telephone' => '01 23 45 67 89', 'regime_tva' => 'reel_normal_mensuel', 'option_debits_tva' => false, 'mentions' => ['penalites_retard' => 'Pénalités de retard : trois fois le taux d\'intérêt légal, exigibles dès le lendemain de la date d\'échéance.', 'indemnite_recouvrement' => 'Indemnité forfaitaire pour frais de recouvrement en cas de retard de paiement : 40 €.', 'escompte' => 'Pas d\'escompte pour paiement anticipé.',], 'assurance' => ['assureur' => null, 'adresse' => null, 'contrat' => null, 'couverture' => null,],], 'categorie_operation' => 'livraison_de_biens', 'mentions' => ["Catégorie de l'opération : Livraison de biens"], 'consultation_vies' => null, 'reglements' => [['paiement_id' => $paiement->id, 'mode' => 'carte_bancaire', 'reference' => 'TRX-42', 'montant' => 2950]], 'credits_avoir' => [],],], $this->contenu($vente)['donnees'])
3. $this->assertSame(['montant' => 2950, 'perpetuel_reel' => 2950, 'perpetuel_absolu' => 2950], $this->contenu($vente)['gt'])
4. $this->assertSame(['paiement' => ['client_id' => $client->id, 'mode' => 'carte_bancaire', 'montant' => 2950, 'reference' => 'TRX-42', 'notes' => null, 'recu_le' => '2026-10-09', 'cree_par' => $vendeur->id], 'contre_passe' => null, 'client' => $ficheDuClient, 'allocations' => [['facture_id' => $ticket->id, 'numero' => 'TK-LYON1-2026-000001', 'montant' => 2950]], 'credits_imputes' => [],], $this->contenu($encaissement)['donnees'])
5. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256)) ⟵ EmissionSigneeTest::assertSignatureValide()
6. $this->assertSignatureValide($vente)
7. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256)) ⟵ EmissionSigneeTest::assertSignatureValide()
8. $this->assertSignatureValide($encaissement)
9. $this->assertIsNotFloat($valeur, "{$cle} est un nombre à virgule flottante.") ⟵ EmissionSigneeTest::assertAucunFlottant()
10. $this->assertAucunFlottant($this->contenu($vente))
11. $this->assertIsNotFloat($valeur, "{$cle} est un nombre à virgule flottante.") ⟵ EmissionSigneeTest::assertAucunFlottant()
12. $this->assertAucunFlottant($this->contenu($encaissement))
13. $this->assertSame(StatutFacture::Payee, $ticket->statut)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_en_franchise_signe_sa_franchise_et_sa_mention`

- **Ligne** : 348
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser(Client::factory()->create(), [[$this->produit('CAF-250', 'Café moulu 250 g', 12), 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertTrue($donnees['document']['franchise_en_base'])
2. $this->assertSame([['taux' => 0, 'ht' => 1200, 'tva' => 0, 'ttc' => 1200]], $donnees['document']['ventilation'])
3. $this->assertSame(["Catégorie de l'opération : Livraison de biens", 'TVA non applicable, art. 293 B du CGI'], $donnees['contexte']['mentions'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_professionnelle_signe_la_tva_calculee_sur_son_total_ht`

- **Ligne** : 365
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create(), [[$this->produit('VIS-001', 'Vis à bois', 1), 1000]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256)) ⟵ EmissionSigneeTest::assertSignatureValide()
2. $this->assertSignatureValide($vente)
3. $this->assertSame(['prix_unitaire_ht' => 833333, 'prix_unitaire_ttc' => 100, 'ht' => 83333, 'tva' => 16667, 'ttc' => 100000], Arr::only($document['lignes'][0], ['prix_unitaire_ht', 'prix_unitaire_ttc', 'ht', 'tva', 'ttc']))
4. $this->assertSame([['taux' => 2000, 'ht' => 83333, 'tva' => 16667, 'ttc' => 100000]], $document['ventilation'])
5. $this->assertSame(['ht' => 83333, 'tva' => 16667, 'ttc' => 100000], $document['totaux'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_contenu_signe_garde_le_pu_ht_a_six_decimales`

- **Ligne** : 384
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create(), [[$this->produit('VIS-001', 'Vis à bois', 1), 1000]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame('0.833333', $facture->lignes->sole()->prix_unitaire_ht)
2. $this->assertSame(['prix_unitaire_ht' => 833333, 'prix_unitaire_ttc' => 100, 'ht' => 83333], Arr::only($ligne, ['prix_unitaire_ht', 'prix_unitaire_ttc', 'ht']))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_intracommunautaire_signe_sa_nature_sa_livraison_et_sa_verification_vies`

- **Ligne** : 401
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [[$this->produit('VIS-001', 'Vis à bois', 25), 12]], [ 'nature_operation' => NatureOperation::LivraisonIntracommunautaire, 'l…` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256)) ⟵ EmissionSigneeTest::assertSignatureValide()
2. $this->assertSignatureValide($vente)
3. $this->assertSame(['nature_operation' => 'livraison_intracommunautaire', 'livraison' => ['adresse' => 'Musterstraße 1', 'complement' => null, 'code_postal' => '10115', 'ville' => 'Berlin', 'pays' => 'DE', 'transport_par' => 'acquereur'], 'date_operation' => ['debut' => null, 'fin' => '2026-10-12'], 'consultation_vies_id' => $consultation->id,], Arr::only($donnees['document'], ['nature_operation', 'livraison', 'date_operation', 'consultation_vies_id']))
4. $this->assertSame(['prix_unitaire_ht' => 20833333, 'prix_unitaire_ttc' => 2500, 'taux_tva' => 0, 'taux_tva_du_prix' => 2000, 'ht' => 25000, 'tva' => 0, 'ttc' => 25000], Arr::only($donnees['document']['lignes'][0], ['prix_unitaire_ht', 'prix_unitaire_ttc', 'taux_tva', 'taux_tva_du_prix', 'ht', 'tva', 'ttc']))
5. $this->assertSame(['Date de la livraison ou de la prestation : 12/10/2026', "Catégorie de l'opération : Livraison de biens", 'Exonération de TVA, article 262 ter I du CGI'], $donnees['contexte']['mentions'])
6. $this->assertSame(['numero_tva' => 'DE123456789', 'valide' => true, 'identifiant' => 'WAPIAAAAW1234567', 'consultee_le' => '2026-10-09T09:00:00+02:00'], $donnees['contexte']['consultation_vies'])
7. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_date_de_l_operation_se_signe_et_sa_mention_seulement_quand_elle_n_est_pas_le_jour_de_l_emission`

- **Ligne** : 448
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [[$vis, 1]], ['date_operation_debut' => '2026-10-05', 'date_operation_fin' => '2026-10-07'])` ; `$this->emettre($client, [[$vis, 2]], ['date_operation_fin' => '2026-10-09'])` ; `$this->emettre($client, [[$vis, 3]])` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([['debut' => '2026-10-05', 'fin' => '2026-10-07'], ['debut' => null, 'fin' => '2026-10-09'], ['debut' => null, 'fin' => null]], array_map(fn (array $donnees): mixed => $donnees['document']['date_operation'], $signes),)
2. $this->assertSame([['Date de la livraison ou de la prestation : du 05/10/2026 au 07/10/2026', "Catégorie de l'opération : Livraison de biens"], ["Catégorie de l'opération : Livraison de biens"], ["Catégorie de l'opération : Livraison de biens"],], array_map(fn (array $donnees): mixed => $donnees['contexte']['mentions'], $signes),)
3. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_date_d_emission_est_l_horodatage_signe`

- **Ligne** : 480
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2027-01-01 00:30:12'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser(Client::factory()->create(), [[$produit, 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
2. $this->assertMemeInstant(self::aParis('2027-01-01 00:30:12'), $ticket->date_emission)
3. $this->assertTrue($ticket->date_emission->equalTo($vente->horodatage))
4. $this->assertSame('20261231233012Z', $this->contenu($vente)['horodatage'])
5. $this->assertSame('TK-LYON1-2027-000001', $ticket->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_heure_qui_se_repete_au_passage_a_l_heure_d_hiver_garde_l_instant_de_chaque_emission`

- **Ligne** : 503
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::enUtc('2026-10-25 00:30:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($client, [[$produit, 1]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['20261025003000Z', '2026-10-25T02:30:00+02:00'], [$this->contenu($venteDuTicket)['horodatage'], $this->contenu($venteDuTicket)['donnees']['document']['date_emission']])
2. $this->assertSame(['20261025011000Z', '2026-10-25T02:10:00+01:00'], [$this->contenu($venteDeLAvoir)['horodatage'], $this->contenu($venteDeLAvoir)['donnees']['document']['date_emission']])
3. $this->assertTrue($ticket->fresh()->date_emission->equalTo($venteDuTicket->horodatage))
4. $this->assertTrue($avoir->fresh()->date_emission->equalTo($venteDeLAvoir->horodatage))
5. $this->assertTrue($avoir->fresh()->date_emission->greaterThan($ticket->fresh()->date_emission))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_professionnelle_sans_reglement_signe_son_echeance_et_aucun_reglement`

- **Ligne** : 523
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [[$produit, 10]], ['conditions_paiement' => 'Paiement à 30 jours', 'notes' => 'Livraison au dépôt'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'facture']], $this->registre())
2. $this->assertSame('FAC-LYON1-2026-000001', $donnees['document']['numero'])
3. $this->assertSame(['2026-11-08', 'Paiement à 30 jours', 'Livraison au dépôt'], [$donnees['document']['date_echeance'], $donnees['document']['conditions_paiement'], $donnees['document']['notes']])
4. $this->assertSame(['ht' => 10000, 'tva' => 2000, 'ttc' => 12000], $donnees['document']['totaux'])
5. $this->assertSame(['type_client' => 'professionnel', 'nom' => 'Atelier Durand', 'siren' => '100000009', 'siret' => '10000000900017', 'numero_tva' => 'FR88100000009', 'etabli_en_france' => true], Arr::only($donnees['document']['client'], ['type_client', 'nom', 'siren', 'siret', 'numero_tva', 'etabli_en_france']),)
6. $this->assertSame([], $donnees['contexte']['reglements'])
7. $this->assertSame([], $donnees['contexte']['credits_avoir'])
8. $this->assertSame(StatutFacture::Emise, $facture->statut)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_emetteur_signe_son_capital_son_immatriculation_et_ses_mentions_entre_professionnels`

- **Ligne** : 553
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create(), [[$this->produit('A-020', 'Article à 20 €', 20), 1]])` ; `$this->reglerLaSociete(app(TenantContext::class)->magasin(), ['capital_social' => '20000.00'])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([1000000, 'RCS Lyon'], [$emetteur['capital_social'], $emetteur['immatriculation']])
2. $this->assertSame(['penalites_retard' => 'Pénalités : 3 fois le taux légal.', 'indemnite_recouvrement' => 'Indemnité de recouvrement : 40 €.', 'escompte' => 'Escompte de 1 % sous 8 jours.',], $emetteur['mentions'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_signe_est_la_copie_figee_que_la_fiche_modifiee_ne_change_pas`

- **Ligne** : 581
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [[$this->produit('A-020', 'Article à 20 €', 20), 1]])` ; `app(ContenuFiscal::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame($signe, app(ContenuFiscal::class)->blocDocument($facture->fresh()))
2. $this->assertSame(['type_client' => 'professionnel', 'nom' => 'Atelier Durand', 'siren' => '100000009', 'etabli_en_france' => true], Arr::only($signe['client'], ['type_client', 'nom', 'siren', 'etabli_en_france']),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_grands_totaux_avancent_a_chaque_ticket_et_a_chaque_avoir`

- **Ligne** : 603
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($client, [[$centEuros, 1], [$vingtEuros, 1]])` ; `$this->encaisser($client, [[$cinquanteEuros, 1]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $premier->lignes->firstWhere('produit_id', $vingtEuros->id)->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['montant' => 12000, 'perpetuel_reel' => 12000, 'perpetuel_absolu' => 12000], $this->contenu($this->enregistrementDe($premier, ChaineFiscale::Vente))['gt'])
2. $this->assertSame(['montant' => 5000, 'perpetuel_reel' => 17000, 'perpetuel_absolu' => 17000], $this->contenu($this->enregistrementDe($deuxieme, ChaineFiscale::Vente))['gt'])
3. $this->assertSame(['montant' => -2000, 'perpetuel_reel' => 15000, 'perpetuel_absolu' => 19000], $this->contenu($this->enregistrementDe($avoir, ChaineFiscale::Vente))['gt'])
4. $this->assertSame(['gt_reel' => 15000, 'gt_absolu' => 19000], Arr::only(TeteRegistreFiscal::query()->sole()->chaines['vente'], ['gt_reel', 'gt_absolu']))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_sur_un_ticket_signe_en_negatif_ses_lignes_d_origine_et_journalise_l_annulation`

- **Ligne** : 626
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `responsableDeTest()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `$this->encaisser($client, [[$produit, 2]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 1]], 'Article abîmé')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertSame([['evenement', 1, '260'], ['encaissement', 1, 'paiement'], ['vente', 1, 'ticket'], ['vente', 2, 'avoir'], ['evenement', 2, '190']], $this->registre())
2. $this->assertSame(['numero' => 'AV-LYON1-2026-000001', 'date_emission' => '2026-10-09T10:15:30+02:00', 'client' => ['id' => $client->id, 'comptoir' => false, 'type_client' => 'particulier', 'nom' => 'Claire Petit', 'adresse' => null, 'complement_adresse' => null, 'code_postal' => null, 'ville' => null, 'pays' => 'FR', 'siren' => null, 'siret' => null, 'numero_tva' => null, 'identifiant_etranger' => null, 'etabli_en_france' => true,], 'franchise_en_base' => false, 'nature_operation' => 'vente_france', 'regularisation' => false, 'cree_par' => $vendeur->id, 'devise' => 'EUR', 'motif' => 'Article abîmé', 'corrige' => 'ticket', 'documents_corriges' => [['numero' => 'TK-LYON1-2026-000001', 'date_emission' => '2026-10-09']], 'lignes' => [['ordre' => 0, 'nature' => 'bien', 'produit_id' => $produit->id, 'reference' => 'A-020', 'description' => 'Article à 20 €', 'quantite' => -1, 'prix_unitaire_ht' => 16666667, 'prix_unitaire_ttc' => 2000, 'taux_tva' => 2000, 'taux_tva_du_prix' => 2000, 'remise' => 0, 'ht' => -1667, 'tva' => -333, 'ttc' => -2000, 'origine' => ['ligne_facture_id' => $ligne->id, 'facture_id' => $ticket->id, 'numero' => 'TK-LYON1-2026-000001']],], 'ventilation' => [['taux' => 2000, 'ht' => -1667, 'tva' => -333, 'ttc' => -2000]], 'totaux' => ['ht' => -1667, 'tva' => -333, 'ttc' => -2000],], $donnees['document'])
3. $this->assertSame([], $donnees['contexte']['imputations'])
4. $this->assertSame(-2000, $this->contenu($vente)['gt']['montant'])
5. $this->assertSame(['code' => 190, 'libelle' => 'Annulation de ticket (avoir sur des tickets de caisse)', 'details' => ['avoir' => 'AV-LYON1-2026-000001', 'tickets' => ['TK-LYON1-2026-000001'], 'montant_ttc' => -2000, 'sequence_vente' => 2, 'motif' => 'Article abîmé'],], $this->contenu($annulation)['donnees'])
6. $this->assertDatabaseMissing('traces_evenements', ['enregistrement_fiscal_id' => $annulation->id])
7. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256)) ⟵ EmissionSigneeTest::assertSignatureValide()
8. $this->assertSignatureValide($vente)
9. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256)) ⟵ EmissionSigneeTest::assertSignatureValide()
10. $this->assertSignatureValide($annulation)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_sur_une_facture_signe_son_imputation_sans_annulation_de_ticket`

- **Ligne** : 693
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [[$produit, 3]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['facture', [['numero' => 'FAC-LYON1-2026-000001', 'date_emission' => '2026-10-09']]], [$donnees['document']['corrige'], $donnees['document']['documents_corriges']])
2. $this->assertSame([['facture_id' => $facture->id, 'numero' => 'FAC-LYON1-2026-000001', 'montant' => 2000]], $donnees['contexte']['imputations'])
3. $this->assertSame([['evenement', 1, '260'], ['vente', 1, 'facture'], ['vente', 2, 'avoir']], $this->registre())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_couverte_par_un_credit_d_avoir_signe_le_credit_et_aucun_reglement`

- **Ligne** : 713
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser($client, [[$produit, 1]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $premier->lignes->sole()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([['avoir_id' => $avoir->id, 'numero' => 'AV-LYON1-2026-000001', 'montant' => 6000]], $contexte['credits_avoir'])
2. $this->assertSame([], $contexte['reglements'])
3. $this->assertSame(1, Paiement::query()->count())
4. $this->assertSame(1, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Encaissement->value)->count())
5. $this->assertSame(StatutFacture::Payee, $ticket->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_de_trois_factures_signe_un_encaissement_avec_ses_trois_imputations`

- **Ligne** : 732
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:30'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, [[$produit, 1]])` ; `$this->emettre($client, [[$produit, 2]])` ; `$this->emettre($client, [[$produit, 3]])` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Virement->value, 'montant' => '120.00', 'reference' => 'VIR-7', 'recu_le' => Cale…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(1, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Encaissement->value)->count())
2. $this->assertSame(['mode' => 'virement', 'montant' => 12000, 'reference' => 'VIR-7'], Arr::only($this->contenu($encaissement)['donnees']['paiement'], ['mode', 'montant', 'reference']))
3. $this->assertSame([['facture_id' => $factures[0]->id, 'numero' => 'FAC-LYON1-2026-000001', 'montant' => 2000], ['facture_id' => $factures[1]->id, 'numero' => 'FAC-LYON1-2026-000002', 'montant' => 4000], ['facture_id' => $factures[2]->id, 'numero' => 'FAC-LYON1-2026-000003', 'montant' => 6000],], $this->contenu($encaissement)['donnees']['allocations'])
4. $this->assertArrayNotHasKey('gt', $this->contenu($encaissement))
5. $this->assertSame(1, openssl_verify($enregistrement->contenu, base64_decode(strtr($enregistrement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256)) ⟵ EmissionSigneeTest::assertSignatureValide()
6. $this->assertSignatureValide($encaissement)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_l_emission_echoue_entierement`

- **Ligne** : 762
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 3]])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), ModuleFiscalNonConfigureException::class)
2. $this->assertSame([StatutFacture::Brouillon, null, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero, $brouillon->fresh()->date_emission])
3. $this->assertSame($avant, $this->instantaneDesTables('sequences_documents', 'mouvements_stock'))
4. $this->assertSame(10, $produit->fresh()->stock_quantite)
5. $this->assertDatabaseCount('enregistrements_fiscaux', 0)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_la_caisse_n_enregistre_rien`

- **Ligne** : 778
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser(Client::factory()->create(), [[$produit, 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => $this->encaisser(Client::factory()->create(), [[$produit, 1]]), ModuleFiscalNonConfigureException::class)
2. $this->assertDatabaseCount('factures', 0)
3. $this->assertDatabaseCount('paiements', 0)
4. $this->assertDatabaseCount('enregistrements_fiscaux', 0)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_n_ecrit_que_dans_le_registre_de_son_magasin`

- **Ligne** : 795
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->encaisser(Client::factory()->create(), [[$this->produit('B-050', 'Article de B', 50), 1]])` ; `$this->encaisser(Client::factory()->create(), [[$this->produit('A-020', 'Article de A', 20), 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([1, null], [$vente->sequence, $vente->signature_precedente])
2. $this->assertSame(['montant' => 2000, 'perpetuel_reel' => 2000, 'perpetuel_absolu' => 2000], $this->contenu($vente)['gt'])
3. $this->assertSame($avantRegistreDeB, $registreDeB())
4. $this->assertSame($avantTeteDeB, $teteDeB())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_emission_verrouille_le_registre_puis_la_facture_puis_la_numerotation`

- **Ligne** : 819
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit('A-020', 'Article à 20 €', 20)->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
2. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
3. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
4. $this->assertLessThan($facture, $registre)
5. $this->assertLessThan($numerotation, $facture)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_caisse_verrouille_le_registre_avant_toute_lecture`

- **Ligne** : 837
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs(self::auteur())`.
- **Geste** : `app(EnregistrerVenteCaisseAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]], $reglement)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, $this->position($requetes, 'select * from "tetes_registre_fiscal"'))
2. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
3. $this->assertLessThan($this->position($requetes, 'insert into "factures"'), $this->position($requetes, 'select * from "tetes_registre_fiscal"'))
4. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
5. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_verrouille_le_registre_avant_toute_lecture`

- **Ligne** : 858
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs(self::auteur())`.
- **Geste** : `$this->encaisser(Client::factory()->create(), [[$this->produit('A-020', 'Article à 20 €', 20), 1]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ligne->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, $this->position($requetes, 'select * from "tetes_registre_fiscal"'))
2. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
3. $this->assertLessThan($this->position($requetes, 'insert into "avoirs"'), $this->position($requetes, 'select * from "lignes_facture"'))
4. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
5. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_pour_le_client_d_un_autre_magasin_est_refuse`

- **Ligne** : 877
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $clientDeB, [['ligne_facture_id' => 1, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(EnregistrerAvoirAction::class)->handle(self::auteur(), $clientDeB, [['ligne_facture_id' => 1, 'quantite' => 1]]), LogicException::class, 'Ce client n\'est pas un client du magasin.')
2. $this->assertSame(0, Avoir::query()->withoutGlobalScope(MagasinScope::class)->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_verrouille_le_registre_avant_toute_lecture`

- **Ligne** : 894
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinActif()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs(self::auteur())`.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create(), [[$this->produit('A-020', 'Article à 20 €', 20), 1]])` ; `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Virement->value, 'montant' => '20.00', 'recu_le' => Calendrier::deParis()->aujour…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, $this->position($requetes, 'select * from "tetes_registre_fiscal"'))
2. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
3. $this->assertLessThan($this->position($requetes, 'select * from "factures"'), $this->position($requetes, 'insert into "paiements"'))
4. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
5. $this->fail("Aucune requête ne commence par : {$debut}") ⟵ EmissionSigneeTest::position()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
