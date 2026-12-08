# `tests/Feature/Facturation/EmetteurFigeTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (16)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 76 ; sorts : adapter 16

## `test_le_pdf_d_une_facture_emise_garde_l_identite_et_les_mentions_du_jour_de_son_emission`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`, `EN_TETE_DU_PORT`, `SOCIETE_DU_PORT`, `ASSURANCE_DU_PORT`, `PENALITES`, `INDEMNITE`, `ESCOMPTE_DU_PORT`, `CATEGORIE`, `OPTION_DEBITS`.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create())` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DES_QUAIS)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(self::EN_TETE_DU_PORT, $this->enTete($html))
2. $this->assertSame(self::SOCIETE_DU_PORT, $this->societe($html))
3. $this->assertSame([self::ASSURANCE_DU_PORT, self::PENALITES, self::INDEMNITE, self::ESCOMPTE_DU_PORT, self::CATEGORIE, self::OPTION_DEBITS], $this->pieds($html))
4. $this->assertSame(RegimeTva::ReelNormalMensuel, $facture->fresh()->emetteur()->regimeTva)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_un_ticket_emis_garde_son_emetteur`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinDuPort()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`, `EN_TETE_DU_PORT`, `SOCIETE_DU_PORT`, `ASSURANCE_DU_PORT`, `CATEGORIE`, `OPTION_DEBITS`.
- **Geste** : `$this->emettre(Client::factory()->create())` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DES_QUAIS)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(self::EN_TETE_DU_PORT, $this->enTete($html))
2. $this->assertSame(self::SOCIETE_DU_PORT, $this->societe($html))
3. $this->assertSame([self::ASSURANCE_DU_PORT, self::CATEGORIE, self::OPTION_DEBITS], $this->pieds($html))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_un_avoir_emis_garde_son_emetteur`

- **Ligne** : 220
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`, `IDENTITE_DU_CANAL`, `EN_TETE_DES_QUAIS`, `SOCIETE_DES_QUAIS`, `ASSURANCE_DES_QUAIS`, `CATEGORIE`, `EN_TETE_DU_PORT`, `SOCIETE_DU_PORT`.
- **Geste** : `$this->emettre($client)` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DES_QUAIS)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->firstOrFail()->id, 'quantite' => 1]])` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DU_CANAL)` ; `app(AvoirPdfGenerator::class)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([self::EN_TETE_DES_QUAIS, self::SOCIETE_DES_QUAIS], [$this->enTete($htmlDeLAvoir), $this->societe($htmlDeLAvoir)])
2. $this->assertSame([self::ASSURANCE_DES_QUAIS, self::CATEGORIE], $this->pieds($htmlDeLAvoir))
3. $this->assertSame([self::EN_TETE_DU_PORT, self::SOCIETE_DU_PORT], [$this->enTete($htmlDeLaFacture), $this->societe($htmlDeLaFacture)])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_lit_l_identite_actuelle_et_un_devis_envoye_garde_celle_de_son_envoi`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()`, `produit()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`, `EN_TETE_DES_QUAIS`, `SOCIETE_DES_QUAIS`, `ASSURANCE_DES_QUAIS`, `PENALITES`, `INDEMNITE`, `ESCOMPTE_DES_QUAIS`, `CATEGORIE`, `EN_TETE_DU_PORT`, `SOCIETE_DU_PORT`, `ASSURANCE_DU_PORT`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), $client, [['produit_id' => $this->produit()->id, 'quantite' => 1]]))` ; `app(CreerDevisAction::class)` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DES_QUAIS)` ; `app(FacturePdfGenerator::class)` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame([self::EN_TETE_DES_QUAIS, self::SOCIETE_DES_QUAIS], [$this->enTete($htmlDuBrouillon), $this->societe($htmlDuBrouillon)])
2. $this->assertSame([self::ASSURANCE_DES_QUAIS, self::PENALITES, self::INDEMNITE, self::ESCOMPTE_DES_QUAIS, self::CATEGORIE], $this->pieds($htmlDuBrouillon))
3. $this->assertSame([self::EN_TETE_DU_PORT, self::SOCIETE_DU_PORT], [$this->enTete($htmlDuDevis), $this->societe($htmlDuDevis)])
4. $this->assertSame(self::ASSURANCE_DU_PORT, $this->pieds($htmlDuDevis)[0])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_repasse_en_brouillon_perd_son_emetteur_fige_et_fige_celui_de_son_nouvel_envoi`

- **Ligne** : 267
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()`, `produit()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`, `IDENTITE_DU_CANAL`, `EN_TETE_DES_QUAIS`, `SOCIETE_DES_QUAIS`, `ASSURANCE_DES_QUAIS`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DES_QUAIS)` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis->fresh(), $client, [['produit_id' => $this->produit()->id, 'quantite' => 2]])` ; `app(DevisPdfGenerator::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertNull($devis->fresh()->emetteur_fige)
2. $this->assertSame('Boutique du Port', $devis->fresh()->emetteur_fige['nom'])
3. $this->assertSame([StatutDevis::Brouillon, null], [$modifie->statut, $modifie->emetteur_fige])
4. $this->assertSame([self::EN_TETE_DES_QUAIS, self::SOCIETE_DES_QUAIS, self::ASSURANCE_DES_QUAIS], [$this->enTete($htmlDuBrouillon), $this->societe($htmlDuBrouillon), $this->pieds($htmlDuBrouillon)[0]])
5. $this->assertSame([self::EN_TETE_DES_QUAIS, self::SOCIETE_DES_QUAIS, self::ASSURANCE_DES_QUAIS], [$this->enTete($htmlDuRenvoi), $this->societe($htmlDuRenvoi), $this->pieds($htmlDuRenvoi)[0]])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_piece_jointe_d_un_envoi_reproduit_le_document_tel_qu_emis`

- **Ligne** : 293
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`, `PENALITES`, `INDEMNITE`, `ESCOMPTE_DU_PORT`.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create())` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DES_QUAIS)` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture->fresh(), 'compta@client.fr', null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('compta@client.fr') && $mail->hasSubject("Facture {$facture->numero} — Boutique du Port") && $mail->attachments()[0]->as === "facture-{$facture->numero}.pdf")
2. $this->assertSame(['nom' => 'Boutique du Port', 'raison_sociale' => 'Martin et Fils', 'forme_juridique' => 'SARL', 'entrepreneur_individuel' => false, 'capital_social' => 1000000, 'capital_variable' => false, 'siren' => '121212120', 'siret' => '12121212000012', 'immatriculation' => 'RCS Marseille', 'numero_tva' => 'FR56121212120', 'adresse' => '12 quai des Pêcheurs', 'complement_adresse' => null, 'code_postal' => '13002', 'ville' => 'Marseille', 'pays' => 'FR', 'siege' => ['adresse' => '1 rue de la République', 'complement_adresse' => null, 'code_postal' => '13001', 'ville' => 'Marseille',], 'email' => 'contact@boutique-du-port.fr', 'telephone' => '04 91 00 00 00', 'regime_tva' => 'reel_normal_mensuel', 'option_debits_tva' => true, 'mentions' => ['penalites_retard' => self::PENALITES, 'indemnite_recouvrement' => self::INDEMNITE, 'escompte' => self::ESCOMPTE_DU_PORT,], 'assurance' => ['assureur' => 'Mutuelle du Littoral', 'adresse' => '4 rue Paradis, 13001 Marseille', 'contrat' => 'RC-2026-118', 'couverture' => 'France métropolitaine',],], $emetteursImprimes->sole()->enTableau())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_d_un_document_emis_presente_l_emetteur_de_sa_piece_jointe_meme_parti_apres_un_changement`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create())` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $facture, 'compta@client.fr', null)` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DES_QUAIS)` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['Boutique du Port', 'Martin et Fils', '12 quai des Pêcheurs', '13002', 'Marseille', '12121212000012'], [$pieceJointe->nom, $pieceJointe->raisonSociale, $pieceJointe->adresse, $pieceJointe->codePostal, $pieceJointe->ville, $pieceJointe->siret],)
2. $this->assertSame(['expediteur' => 'Boutique du Port', 'reponse' => ['bonjour@boutique-des-quais.fr', 'Boutique du Port'], 'objet' => "Facture {$facture->numero} — Boutique du Port", 'en_tete' => ['Boutique du Port'], 'signature' => ['Cordialement, Boutique du Port'], 'pied' => ['Martin et Fils · 12 quai des Pêcheurs · 13002 Marseille', 'Tél. 04 72 00 00 00 · bonjour@boutique-des-quais.fr', 'SIRET 12121212000012',],], $this->donneesDe(Mail::sent(DocumentMail::class)->sole()))
3. $this->assertSame("Facture {$facture->numero} — Boutique du Port", $envoi->fresh()->objet)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_e_mail_d_un_devis_presente_l_emetteur_fige_a_son_envoi_meme_parti_apres_un_changement`

- **Ligne** : 395
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'achats@client.fr', null)` ; `$this->changerLIdentiteDuMagasin($magasin, self::IDENTITE_DES_QUAIS)` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertCount(0, $emetteursImprimes, 'Le devis envoyé part sans PDF : aucun n\'est fabriqué.')
2. $this->assertSame(['expediteur' => 'Boutique du Port', 'reponse' => ['bonjour@boutique-des-quais.fr', 'Boutique du Port'], 'objet' => "Devis {$numero} — Boutique du Port", 'en_tete' => ['Boutique du Port'], 'signature' => ['Cordialement, Boutique du Port'], 'pied' => ['Martin et Fils · 12 quai des Pêcheurs · 13002 Marseille', 'Tél. 04 72 00 00 00 · bonjour@boutique-des-quais.fr', 'SIRET 12121212000012',],], $this->donneesDe(Mail::sent(DocumentMail::class)->sole()))
3. $this->assertSame("Devis {$numero} — Boutique du Port", $envoi->fresh()->objet)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_et_l_e_mail_d_un_devis_accepte_gardent_l_emetteur_fige_a_son_envoi_meme_partis_apres_un_changement`

- **Ligne** : 430
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTITE_DES_QUAIS`, `ASSURANCE_DU_PORT`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), app(EmettreDevisAction::class)->handle(self::auteur(), $devis))` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $devis, 'achats@client.fr', null)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['Boutique du Port', 'Martin et Fils', self::ASSURANCE_DU_PORT], [$emetteursImprimes->sole()->nom, $emetteursImprimes->sole()->raisonSociale, $emetteursImprimes->sole()->ligneDeLAssurance()])
2. $this->assertSame(['expediteur' => 'Boutique du Port', 'reponse' => ['bonjour@boutique-des-quais.fr', 'Boutique du Port'], 'objet' => "Devis {$numero} — Boutique du Port", 'en_tete' => ['Boutique du Port'], 'signature' => ['Cordialement, Boutique du Port'], 'pied' => ['Martin et Fils · 12 quai des Pêcheurs · 13002 Marseille', 'Tél. 04 72 00 00 00 · bonjour@boutique-des-quais.fr', 'SIRET 12121212000012',],], $this->donneesDe(Mail::sent(DocumentMail::class)->sole()))
3. $this->assertSame("Devis {$numero} — Boutique du Port", $envoi->fresh()->objet)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_d_une_facture_emise_garde_le_siege_la_forme_et_le_capital_du_jour_de_son_emission`

- **Ligne** : 466
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasinDuPort()`, `produit()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SOCIETE_DU_PORT`.
- **Geste** : `$this->emettre(Client::factory()->professionnel()->create())` ; `$this->reglerLaSociete($magasin, [ 'forme_juridique' => FormeJuridique::Sas, 'capital_variable' => true, 'capital_social' => '25000.00', 'siege_adres…` ; `app(FacturePdfGenerator::class)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(self::SOCIETE_DU_PORT, $this->societe($html))
2. $this->assertStringStartsWith('Martin et Fils SAS à capital variable, au capital de 25 000,00 € · Siège social : 2 boulevard Longchamp, 13004 Marseille · ', $this->societe($htmlDUnBrouillon))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siege_identique_a_l_adresse_du_magasin_n_est_imprime_qu_une_fois`

- **Ligne** : 492
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinDuPort()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre(Client::factory()->create())` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('</div>12 quai des Pêcheurs<br>13002 Marseille<br>FR<br>SIRET : 12121212000012<br>', $this->enTete($html))
2. $this->assertSame('Martin et Fils SARL au capital de 10 000,00 € · Siège social et établissement · SIREN : 121212120 · RCS Marseille · TVA intracommunautaire : FR56121212120', $this->societe($html))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_entrepreneur_individuel_imprime_la_mention_ei_son_adresse_d_entreprise_et_aucun_capital`

- **Ligne** : 508
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinDuPort()`, `societe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `EN_TETE_DU_PORT`.
- **Geste** : `$this->emettre(Client::factory()->create())` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(self::EN_TETE_DU_PORT, $this->enTete($html))
2. $this->assertSame('Jean Martin EI · Adresse de l\'entreprise : 1 rue de la République, 13001 Marseille · SIREN : 121212120 · RM 13 · TVA intracommunautaire : FR56121212120', $this->societe($html))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_mention_ei_est_ajoutee_quand_elle_manque_et_jamais_doublee`

- **Ligne** : 548
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinDuPort()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($denominationImprimee, Emetteur::duMagasin($magasin)->denominationImprimee())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_sous_chaine_ei_dans_un_mot_ne_vaut_pas_mention`

- **Ligne** : 560
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinDuPort()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['SEIGNEUR EI', 'Peinture Dupont EI', 'SEIGNEUR'], [Emetteur::duMagasin($seigneur)->denominationImprimee(), Emetteur::duMagasin($peinture)->denominationImprimee(), Emetteur::duMagasin($societe)->denominationImprimee()],)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_emis_sans_enregistrement_signe_refuse_de_produire_son_pdf`

- **Ligne** : 577
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `magasinDuPort()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit()->id, 'quantite' => 1]])` ; `DB::table('factures')` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => app(FacturePdfGenerator::class)->generer($brouillon->fresh()), DocumentSansEnregistrementSigneException::class, 'Le ticket TK-PORT-2026-000009 n\'a aucun enregistrement signé au registre fiscal : son PDF n\'est pas produit.',)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_emetteur_d_un_magasin_n_a_aucun_marqueur_et_un_contenu_signe_marque_garde_son_filigrane`

- **Ligne** : 597
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinDuPort()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertArrayNotHasKey('demonstration', $signe)
2. $this->assertSame([false, null, null], [$emetteur->estDemonstration, $emetteur->filigrane(), $emetteur->bandeau(true)])
3. $this->assertEquals($emetteur, Emetteur::duContenuSigne($signe))
4. $this->assertSame([true, 'DÉMONSTRATION — SANS VALEUR', 'TICKET DE DÉMONSTRATION — NE PAS REMETTRE À UN CLIENT', 'DÉMONSTRATION — SANS VALEUR'], [$marque->estDemonstration, $marque->filigrane(), $marque->bandeau(true), $marque->bandeau(false)],)
5. $this->assertTrue($marque->enTableau()['demonstration'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
