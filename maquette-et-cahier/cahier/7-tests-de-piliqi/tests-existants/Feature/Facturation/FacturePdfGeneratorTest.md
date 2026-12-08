# `tests/Feature/Facturation/FacturePdfGeneratorTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (45)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 45 ; **assertions** (développées dans les aides) : 257 ; sorts : adapter 41, garder 4

## `test_genere_un_pdf_non_vide_pour_une_facture_emise`

- **Ligne** : 55
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 2], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringStartsWith('%PDF', $contenu)
2. $this->assertGreaterThan(500, strlen($contenu))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pdf_d_une_page_pese_moins_de_150_ko_et_garde_ses_textes`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quanti…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 2], ])` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertLessThan(150 * 1024, strlen($contenu))
2. $this->assertSame(0, $verification->exitCode(), $verification->output().$verification->errorOutput())
3. $this->assertCount(1, $pages)
4. $this->assertStringContainsString((string) $facture->numero, $textes)
5. $this->assertStringContainsString('Câble électrique tressé', $textes)
6. $this->assertStringContainsString('Page 1 sur 1', $textes)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_genere_le_pdf_de_la_facture_d_un_client_archive`

- **Ligne** : 107
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertStringStartsWith('%PDF', $generateur->generer($facture)->output())
2. $this->assertSame("ticket-{$facture->numero}.pdf", $generateur->nomFichier($facture))
3. $this->assertStringContainsString('Jeanne Archivée', $this->rendu($facture))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_du_client_ne_s_imprime_que_pour_un_professionnel`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client->fresh(), [ ['produit_id' => $produit->id, 'quantite' => 1], …` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client->fresh(), [ ['produit_id' => $produit->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertStringContainsString('SIRET : 12121212000012<br>', $this->rendu($facture))
2. $this->assertSame('98765432100013', $ticket->client_siret)
3. $this->assertStringContainsString('<td class="bloc"><div class="titre">Client</div><strong>Jean Dupont</strong><br>3 place du Marché<br>75011 Paris<br></td>', $this->compacte($this->rendu($ticket)),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_imprime_l_adresse_le_pays_et_le_numero_de_tva_d_un_client_etranger`

- **Ligne** : 156
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (etranger)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertStringContainsString('<td class="bloc"><div class="titre">Facturé à</div><strong>Brasserie de Namur</strong><br>Rue de Fer 12<br>Boîte 3<br>5000 Namur<br>BE<br>N° TVA : BE0123456789<br></td>', $this->compacte($this->rendu($facture)),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_mention_de_loption_pour_les_debits_suit_le_choix_du_magasin`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Magasin (avecLaSociete)`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete(['option_debits_tva' => $optionDebits])->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($optionDebits, str_contains($html, e("Option pour le paiement de la taxe d'après les débits")))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_montre_service_en_gris_a_la_place_de_la_reference`

- **Ligne** : 235
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Magasin`, `Client (professionnel)`, `Client`, `Service` ; aides : `produitAVingtPourCent()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre($client, [ ['produit_id' => $this->produitAVingtPourCent('ECR-01', '120.00')->id, 'quantite' => 1], ['service_id' => Service::factory(…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertStringContainsString('<td class="reference">ECR-01</td>', $tableau)
2. $this->assertStringContainsString('<td class="reference service">Service</td>', $tableau)
3. $this->assertStringContainsString('table.lignes .reference.service { color: #9aa5b1; }', $html)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_indique_la_categorie_de_l_operation`

- **Ligne** : 256
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Magasin`, `Client (professionnel)`, `Produit`, `Service` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, array_map( fn (string $nature): array => [ ...($nature === '…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, array_map( fn (string $nature): array => [ ...($nature === 'bien' ? ['produit_id' => Produit::factory()->create(['s…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertStringContainsString(e("Catégorie de l'opération : {$categorie}").'</div>', $html)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_imprime_l_identite_legale_du_magasin`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)` ; aides : `factureEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete([ 'raison_sociale' => 'Martin et Fils', 'forme_juridique' => FormeJuridique::Sarl, 'capital_social' => '10000…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('<div class="magasin-nom">Boutique du Port</div>12 quai des Pêcheurs<br>Bâtiment B<br>13002 Marseille<br>FR<br>' .'SIRET : 12121212000012<br>Tél. 04 91 00 00 00 · contact@boutique-du-port.fr</td>', $html,)
2. $this->assertStringContainsString('<div id="pied-de-page"><div class="identite">Martin et Fils SARL au capital de 10 000,00 € · ' .'Siège social : 1 rue de la République, 13001 Marseille · SIREN : 121212120 · RCS Marseille · ' .'TVA intracommunautaire : FR56121212120</div>', $html,)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identite_non_renseignee_ne_s_imprime_pas`

- **Ligne** : 328
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete([ 'siren' => '121212120', 'raison_sociale' => null, 'forme_juridique' => null, 'capital_social' => null, 'imm…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertStringContainsString('<div class="magasin-nom">Boutique du Port</div>SIRET : 12121212000012</td>', $this->compacte($enTete))
2. $this->assertStringNotContainsString('Tél.', $enTete)
3. $this->assertStringContainsString('<div class="identite">SIREN : 121212120</div>', $this->compacte($html))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_capital_social_non_renseigne_ne_s_imprime_pas`

- **Ligne** : 367
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)` ; aides : `factureEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete([ 'raison_sociale' => 'Martin et Fils', 'forme_juridique' => FormeJuridique::Autre, 'forme_juridique_autre' =…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('<div class="identite">Martin et Fils Société civile · ', $this->compacte($html))
2. $this->assertStringNotContainsString('au capital', $html)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seule_une_facture_a_un_professionnel_imprime_les_mentions_entre_professionnels`

- **Ligne** : 389
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; aides : `factureEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('Échéance le ', $facture)
2. $this->assertSame([3, 0], [collect($mentions)->filter(fn (string $mention): bool => str_contains($facture, '<div class="pied">'.e($mention).'</div>'))->count(), collect($mentions)->filter(fn (string $mention): bool => str_contains($ticket, e($mention)))->count(),])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_imprime_les_mentions_reglees_par_le_magasin`

- **Ligne** : 412
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; aides : `factureEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create(['mention_escompte' => 'Escompte de 1 % pour paiement sous 8 jours.']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('<div class="pied">Escompte de 1 % pour paiement sous 8 jours.</div>', $html)
2. $this->assertStringNotContainsString(e('Pas d\'escompte pour paiement anticipé.'), $html)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_de_fichier_utilise_le_numero_ou_brouillon`

- **Ligne** : 422
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('brouillon-', $generateur->nomFichier($facture))
2. $this->assertSame("facture-{$facture->numero}.pdf", $generateur->nomFichier($facture))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_document_est_nomme_ticket_pour_un_client_particulier`

- **Ligne** : 445
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame("ticket-{$facture->numero}.pdf", $generateur->nomFichier($facture))
2. $this->assertStringContainsString('Ticket de caisse', $html)
3. $this->assertStringNotContainsString('>Facturé à<', $html)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_applique_par_un_avoir_apparait_sur_le_pdf`

- **Ligne** : 475
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $premiereFacture->lignes->firstOrFail()->id, 'quantite' => 1], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([['09/10/2026', 'Avoir', $avoir->fresh()->numero, '60,00 €'], ['Restant dû à l\'émission', '0,00 €']], $reglements)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_impute_apres_l_emission_ne_s_imprime_pas_sur_le_pdf`

- **Ligne** : 544
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create(['code' => 'LYON1']))` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 2]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $this->reglementsImprimes($ticket))
2. $this->assertSame([5000, 5000, 0], [$ticket->fresh()->montantPayeEnCentimes(), $ticket->fresh()->montantCrediteParAvoirEnCentimes(), $ticket->fresh()->montantRestantEnCentimes()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_impute_par_une_contre_passation_apres_l_emission_n_est_pas_nomme`

- **Ligne** : 569
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create(['code' => 'LYON1']))` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $premierAchat->lignes->sole()->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $article(100)->id, 'quantite' => 1]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $article(100)->id, 'quantite' => 1]])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([1000, 8000], [$ticket->fresh()->montantPayeEnCentimes(), $ticket->fresh()->montantCrediteParAvoirEnCentimes()])
2. $this->assertSame([['09/10/2026', 'Avoir', 'AV-LYON1-2026-000001', '50,00 €'], ['Restant dû à l\'émission', '50,00 €']], $this->reglementsImprimes($ticket))
3. $this->assertSame([0, 8000, 2000], [$ticket->fresh()->montantPayeEnCentimes(), $ticket->fresh()->montantCrediteParAvoirEnCentimes(), $ticket->fresh()->montantRestantEnCentimes()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_mention_de_reglement_sur_une_facture_non_payee`

- **Ligne** : 591
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1], ])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertStringNotContainsString('Payé', $html)
2. $this->assertStringNotContainsString('Crédité par avoir', $html)
3. $this->assertStringNotContainsString('Restant dû', $html)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_explique_le_calcul_de_ses_lignes`

- **Ligne** : 628
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Magasin`, `Produit`, `Client (professionnel)`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOTE_DE_CALCUL`, `NOTE_DE_CALCUL_PU_HT_D_UN_ARTICLE`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $professionnel ? Client::factory()->professionnel()->create() : Clien…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $professionnel ? Client::factory()->professionnel()->create() : Client::factory()->create(), [ ['produit_id' => $produit->id…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('<td class="montant">833,33 €</td>', $html)
2. $this->assertStringContainsString(e($note), $html)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_en_franchise_n_a_pas_de_note_de_calcul`

- **Ligne** : 657
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Magasin (avecLaSociete)`, `Produit`, `Client (professionnel)`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete(['regime_tva' => RegimeTva::FranchiseEnBase])->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $professionnel ? Client::factory()->professionnel()->create() : Clien…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $professionnel ? Client::factory()->professionnel()->create() : Client::factory()->create(), [ ['produit_id' => $produit->id…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertStringNotContainsString('<div class="note-calcul">', $this->rendu($facture))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_est_une_page_a4_meme_avec_une_seule_ligne`

- **Ligne** : 673
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)` ; aides : `factureEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete(['siren' => '121212120'])->create())` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(['0.000 0.000 595.280 841.890'], array_column($pages, 'format'))
2. $this->assertLessThan(40 * 72 / 25.4, $this->texte($pages[0], fn (string $texte): bool => str_contains($texte, 'SIREN : 121212120'))['y'])
3. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
4. $this->assertLessThan(15 * 72 / 25.4, $this->texte($pages[0], fn (string $texte): bool => $texte === 'Page 1 sur 1')['y'])
5. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
6. $this->assertStringContainsString('@page { size: A4 portrait;', $this->rendu($facture))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reference_du_produit_est_imprimee_dans_sa_colonne_sans_retour_a_la_ligne`

- **Ligne** : 691
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertStringContainsString('<td class="reference">CABLE USB-C 100W 2M NOIR</td><td>'.e($designation).'<span class="sous">', $this->tableauDesLignes($facture))
2. $this->assertContains('CABLE USB-C 100W 2M NOIR', $textes)
3. $this->assertNotContains($designation, $textes)
4. $this->assertNotEmpty(array_filter($textes, fn (string $texte): bool => str_starts_with($texte, 'Câble USB-C')))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_de_60_caracteres_et_de_grands_montants_laissent_toutes_les_colonnes_dans_la_page`

- **Ligne** : 719
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create(['code' => 'ABCDEFGHIJ']))` ; `$this->emettre(Client::factory()->professionnel()->create(), [ ['produit_id' => $longue->id, 'quantite' => 9000, 'remise_pourcentage' => 12.5], ['pro…` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame([], array_map(fn (array $texte): string => sprintf('%s (de %.2f à %.2f points)', $texte['texte'], $texte['x'], $texte['x'] + $texte['largeur']), $horsDesMarges)) ⟵ TestCase::assertChaqueTexteTientEntreLesMarges()
2. $this->assertChaqueTexteTientEntreLesMarges($page)
3. $this->assertContains($texte, array_column($page['textes'], 'texte'))
4. $this->assertMatchesRegularExpression('#<td class="reference" style="font-size: [1-7]\.\dpt">'.$reference.'</td>#', $this->tableauDesLignes($facture))
5. $this->assertStringContainsString('<td class="reference">TAS-01</td>', $this->tableauDesLignes($facture))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_n_imprime_ni_pu_ttc_ni_tva_ni_total_ttc_par_ligne`

- **Ligne** : 749
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 2]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['Réf.', 'Article', 'Qté', 'PU HT', 'Rem.', 'TVA', 'Total HT'], $this->entetes($tableau))
2. $this->assertStringContainsString('<tr><td class="reference">ECR-15</td><td>Écran 15 pouces<span class="sous">PU HT exact : 100,000000 €</span></td><td class="montant">2</td><td class="montant">100,00 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">200,00 €</td></tr>', $tableau)
3. $this->assertStringNotContainsString('PU TTC', $tableau)
4. $this->assertStringNotContainsString('240,00 €', $tableau)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_imprime_le_pu_ttc_et_le_total_ttc_de_chaque_ligne`

- **Ligne** : 770
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 2]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['Réf.', 'Article', 'Qté', 'PU TTC', 'Rem.', 'TVA', 'Total TTC'], $this->entetes($tableau))
2. $this->assertStringContainsString('<tr><td class="reference">TAS-01</td><td>Tasse</td><td class="montant">2</td><td class="montant">25,00 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">50,00 €</td></tr>', $tableau)
3. $this->assertStringNotContainsString('PU HT', $tableau)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pu_ht_d_un_article_s_imprime_sans_changer_le_total_de_la_ligne`

- **Ligne** : 794
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOTE_DE_CALCUL_PU_HT_D_UN_ARTICLE`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 1000]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['0.833333', '833.33'], [$facture->lignes->sole()->prix_unitaire_ht, $facture->lignes->sole()->montant_ht])
2. $this->assertStringContainsString("<td>Vis<span class=\"sous\">PU HT exact : 0,833333 €</span></td><td class=\"montant\">1\u{202F}000</td><td class=\"montant\">0,83 €</td><td class=\"montant\">—</td><td class=\"montant\">20 %</td><td class=\"montant total-de-la-ligne\">833,33 €</td>", $this->tableauDesLignes($facture))
3. $this->assertSame(1, substr_count($html, '0,833333'))
4. $this->assertStringNotContainsString('830,00 €', $html)
5. $this->assertStringContainsString('<div class="note-calcul">'.e(self::NOTE_DE_CALCUL_PU_HT_D_UN_ARTICLE).'</div>', $this->compacte($html))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_note_de_calcul_est_la_meme_quel_que_soit_le_nombre_d_articles`

- **Ligne** : 817
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOTE_DE_CALCUL_PU_HT_D_UN_ARTICLE`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 100000]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['0.833333', '83333.33'], [$facture->lignes->sole()->prix_unitaire_ht, $facture->lignes->sole()->montant_ht])
2. $this->assertStringContainsString('<td class="montant">0,83 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">83 333,33 €</td>', $this->tableauDesLignes($facture))
3. $this->assertStringContainsString('<div class="note-calcul">'.e(self::NOTE_DE_CALCUL_PU_HT_D_UN_ARTICLE).'</div>', $html)
4. $this->assertStringNotContainsString('deux centimes', $html)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_a_un_professionnel_imprime_le_pu_ht_de_54_17_euros_d_un_article`

- **Ligne** : 841
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 4]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['54.166667', '216.67', '43.33', '260.00'], [$facture->lignes->sole()->prix_unitaire_ht, $facture->lignes->sole()->montant_ht, $facture->total_tva, $facture->total_ttc])
2. $this->assertStringContainsString('<tr><td class="reference">ECR-65</td><td>Écran<span class="sous">PU HT exact : 54,166667 €</span></td><td class="montant">4</td><td class="montant">54,17 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">216,67 €</td></tr>', $this->tableauDesLignes($facture))
3. $this->assertStringContainsString('<td>20 %</td><td class="montant">216,67 €</td><td class="montant">43,33 €</td><td class="montant">260,00 €</td>', $html)
4. $this->assertSame(1, substr_count($html, '54,166667 €'))
5. $this->assertStringNotContainsString($absent, $html)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_savon_a_9_99_euros_ttc_imprime_un_pu_ht_de_8_32_euros`

- **Ligne** : 868
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 3]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['8.325000', '24.97'], [$facture->lignes->sole()->prix_unitaire_ht, $facture->lignes->sole()->montant_ht])
2. $this->assertStringContainsString('<td>Savon<span class="sous">PU HT exact : 8,325000 €</span></td><td class="montant">3</td><td class="montant">8,32 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">24,97 €</td>', $tableau)
3. $this->assertStringNotContainsString($absent, $tableau)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pu_ht_d_un_article_s_imprime_aux_taux_reduits_et_pour_un_petit_prix`

- **Ligne** : 893
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->professionnel()->create(), [ ['produit_id' => $livre->id, 'quantite' => 1], ['produit_id' => $repas->id, 'quantite'…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertStringContainsString('<td class="reference">LIV-01</td><td>Livre<span class="sous">PU HT exact : 9,478673 €</span></td><td class="montant">1</td><td class="montant">9,48 €</td><td class="montant">—</td><td class="montant">5,5 %</td><td class="montant total-de-la-ligne">9,48 €</td>', $tableau)
2. $this->assertStringContainsString('<td class="reference">REP-01</td><td>Repas<span class="sous">PU HT exact : 9,090909 €</span></td><td class="montant">1</td><td class="montant">9,09 €</td><td class="montant">—</td><td class="montant">10 %</td><td class="montant total-de-la-ligne">9,09 €</td>', $tableau)
3. $this->assertStringContainsString('<td class="reference">GOM-01</td><td>Gomme<span class="sous">PU HT exact : 0,825000 €</span></td><td class="montant">1</td><td class="montant">0,82 €</td><td class="montant">—</td><td class="montant">20 %</td><td class="montant total-de-la-ligne">0,82 €</td>', $tableau)
4. $this->assertSame(['19.39', '1.60', '20.99'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_note_de_calcul_explique_le_pu_ht_d_un_article_et_les_mentions_obligatoires_restent`

- **Ligne** : 923
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOTE_DE_CALCUL_PU_HT_D_UN_ARTICLE`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete([ 'raison_sociale' => 'Martin et Fils', 'forme_juridique' => FormeJuridique::Sarl, 'capital_social' => '10000…` ; `$this->emettre(Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 4]], ['conditions_paiement' => 'Virement à…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString('</table><div class="note-calcul">'.e(self::NOTE_DE_CALCUL_PU_HT_D_UN_ARTICLE).'</div>', $html)
2. $this->assertSame(['Martin et Fils SARL au capital de 10 000,00 € · Siège social : 1 rue de la République, 13001 Marseille · SIREN : 121212120 · RCS Marseille · TVA intracommunautaire : FR56121212120', 'Virement à 30 jours.', 'Pénalités de retard : trois fois le taux d\'intérêt légal, exigibles dès le lendemain de la date d\'échéance.', 'Indemnité forfaitaire pour frais de recouvrement en cas de retard de paiement : 40 €.', 'Pas d\'escompte pour paiement anticipé.', 'Catégorie de l\'opération : Livraison de biens',], $this->textesDuPied($html))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_sans_tva_francaise_ticket_ou_facture_n_imprime_que_les_colonnes_ht_et_sa_note_ne_cite_aucune_colonne_absente`

- **Ligne** : 959
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client` ; aides : `produitAVingtPourCent()`, `clientAllemandVerifie()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_A_BERLIN`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->create(), [['produit_id' => $this->produitAVingtPourCent('EXP-01', '7.00')->id, 'quantite' => 3]], [ 'nature_operat…` ; `$this->emettre($this->clientAllemandVerifie(), [['produit_id' => $this->produitAVingtPourCent('LIC-01', '25.00')->id, 'quantite' => 12]], self::LIVRA…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['Réf.', 'Article', 'Qté', 'PU HT', 'Rem.', 'TVA', 'Total HT'], $this->entetes($this->tableauDesLignes($vente)), $vente->numero)
2. $this->assertStringContainsString($ligne, $this->tableauDesLignes($vente), $vente->numero)
3. $this->assertStringContainsString('Vente sans TVA française', $html, $vente->numero)
4. $this->assertStringNotContainsString($colonneAbsente, $html, $vente->numero)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_reglements_de_l_emission_s_impriment_par_mode`

- **Ligne** : 989
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $comptoir, [['ligne_facture_id' => $premier->lignes->sole()->id, 'quantite' => 1]])` ; `app(EnregistrerVenteCaisseAction::class)` ; `->handle(self::auteur(), $comptoir, $article(80), new ReglementComptant([ new PartDeReglement(ModePaiement::Especes, 3000), new PartDeReglement(ModeP…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['09/10/2026', 'Espèces', '', '30,00 €'], ['09/10/2026', 'Carte bancaire', '', '30,00 €'], ['09/10/2026', 'Avoir', 'AV-LYON1-2026-000001', '20,00 €'], ['Restant dû à l\'émission', '0,00 €'],], $this->reglementsImprimes($ticket))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identite_de_la_societe_et_toutes_les_mentions_sont_dans_le_pied_de_page`

- **Ligne** : 1018
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete([ 'raison_sociale' => 'Martin et Fils', 'forme_juridique' => FormeJuridique::Sarl, 'capital_social' => '10000…` ; `$this->emettre(Client::factory()->professionnel()->create(['nom' => 'Acme SARL']), [['produit_id' => Produit::factory()->create(['suivi_stock' => fal…` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['Martin et Fils SARL à capital variable, au capital de 10 000,00 € · Siège social : 1 rue de la République, 13001 Marseille · SIREN : 121212120 · RCS Marseille · TVA intracommunautaire : FR56121212120', 'Virement à 30 jours.', 'Pénalités de retard : trois fois le taux d\'intérêt légal, exigibles dès le lendemain de la date d\'échéance.', 'Indemnité forfaitaire pour frais de recouvrement en cas de retard de paiement : 40 €.', 'Pas d\'escompte pour paiement anticipé.', 'Catégorie de l\'opération : Livraison de biens', 'Option pour le paiement de la taxe d\'après les débits',], $this->textesDuPied($html))
2. $this->assertStringNotContainsString('SIREN', Str::betweenFirst($html, '<table class="en-tete">', '</table>'))
3. $this->assertGreaterThan($this->texte($page, fn (string $texte): bool => str_starts_with($texte, 'Martin et Fils'))['y'], $this->texte($page, fn (string $texte): bool => $texte === 'NET À PAYER')['y'],)
4. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
5. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pied_se_repete_sur_chaque_page_d_une_longue_facture`

- **Ligne** : 1051
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete([ 'raison_sociale' => 'Martin et Fils', 'siege_adresse' => '1 rue de la République', 'siege_code_postal' => '…` ; `$this->emettre(Client::factory()->professionnel()->create(['nom' => 'Acme SARL']), $lignes)` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertGreaterThanOrEqual(3, count($pages))
2. $this->assertSame($this->texte($pages[0], fn (string $texte): bool => str_starts_with($texte, 'Martin et Fils'))['y'], $this->texte($page, fn (string $texte): bool => str_starts_with($texte, 'Martin et Fils'))['y'], 'Page '.($rang + 1),)
3. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
4. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
5. $this->assertNotEmpty($pied, $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
6. $this->assertGreaterThan(max($pied) + 3 * 72 / 25.4, min($corps), $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
7. $this->assertLessThan(min($pied), $this->texte($page, fn (string $texte): bool => $texte === $numero)['y'], $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
8. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes() → FacturePdfGeneratorTest::texte()
9. $this->assertLePiedEstSousLesLignes($page, $this->textesDuPied($this->compacte($this->rendu($facture))), 'Page '.($rang + 1).' sur '.count($pages))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pied_charge_reserve_sa_hauteur_sans_recouvrir_les_lignes`

- **Ligne** : 1082
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)`, `Produit`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete([ 'raison_sociale' => 'Martin et Fils', 'siege_adresse' => '1 rue de la République', 'siege_code_postal' => '…` ; `$this->emettre(Client::factory()->professionnel()->create(['nom' => 'Acme SARL']), $lignes, ['conditions_paiement' => $mention('Conditions :')])` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertGreaterThanOrEqual(2, count($pages))
2. $this->assertNotEmpty($pied, $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
3. $this->assertGreaterThan(max($pied) + 3 * 72 / 25.4, min($corps), $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
4. $this->assertLessThan(min($pied), $this->texte($page, fn (string $texte): bool => $texte === $numero)['y'], $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
5. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes() → FacturePdfGeneratorTest::texte()
6. $this->assertLePiedEstSousLesLignes($page, $textesDuPied, 'Page '.($rang + 1).' sur '.count($pages))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siege_n_est_pas_repete_quand_il_est_l_etablissement`

- **Ligne** : 1112
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)` ; aides : `factureEmise()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete([ 'raison_sociale' => 'Martin et Fils', 'siren' => '121212120', 'siege_adresse' => '12, quai des Pêcheurs', '…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString(' · Siège social et établissement · SIREN : 121212120', $identite)
2. $this->assertStringNotContainsString('Pêcheurs', $identite)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_a_zero_imprime_son_motif_dans_le_tableau_de_tva`

- **Ligne** : 1130
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Magasin (avecLaSociete)`, `Client` ; aides : `clientAllemandVerifie()`, `produitAVingtPourCent()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `LIVRAISON_A_BERLIN`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre($this->clientAllemandVerifie(), [['produit_id' => $this->produitAVingtPourCent('LIC-01', '25.00')->id, 'quantite' => 12]], self::LIVRA…` ; `->set(Magasin::factory()->avecLaSociete(['regime_tva' => RegimeTva::FranchiseEnBase])->create())` ; `$this->emettre(Client::factory()->create(), [['produit_id' => $this->produitAVingtPourCent('TAS-01', '12.00')->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringContainsString($tableauDeLaTva('Exonération de TVA, article 262 ter I du CGI', '250,00 €'), $this->compacte($livraison))
2. $this->assertStringContainsString($tableauDeLaTva('TVA non applicable, art. 293 B du CGI', '12,00 €'), $this->compacte($franchise))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_paye_a_la_caisse_n_imprime_pas_d_echeance`

- **Ligne** : 1148
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre(Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertStringNotContainsString('Échéance', $this->rendu($paye))
2. $this->assertStringContainsString('Échéance le 08/11/2026', $this->rendu($du))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_a_un_professionnel_payee_a_l_emission_imprime_son_echeance`

- **Ligne** : 1166
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Client (professionnel)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([['09/10/2026', 'Virement', 'VIR-42', '30,00 €'], ['Restant dû à l\'émission', '0,00 €']], $this->reglementsImprimes($facture))
2. $this->assertStringContainsString('Échéance le 08/11/2026', $this->rendu($facture))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_reglements_s_impriment_a_gauche_des_totaux_sur_la_meme_bande`

- **Ligne** : 1189
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturePdfGenerator::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturePdfGeneratorTest::ticketDeLaCaisse() → TestCase::ouvrirUneSociete()
2. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
3. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
4. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
5. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
6. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
7. $this->assertNotNull($reglement, $libelle)
8. $this->assertLessThan($totalHt['x'], $reglement['x'] + $reglement['largeur'], $libelle)
9. $this->assertCount(2, array_filter($surLaBande, fn (array $texte): bool => $texte['texte'] === '09/10/2026' && $totalHt['x'] > $texte['x'] + $texte['largeur']))
10. $this->assertEqualsWithDelta($montantARegler['y'], $recapitulatif['y'], 4.0)
11. $this->assertLessThan($recapitulatif['y'], $haut)
12. $this->assertLessThan($montantARegler['x'], $recapitulatif['x'])
13. $this->assertSame([], array_map(fn (array $texte): string => sprintf('%s (de %.2f à %.2f points)', $texte['texte'], $texte['x'], $texte['x'] + $texte['largeur']), $horsDesMarges)) ⟵ TestCase::assertChaqueTexteTientEntreLesMarges()
14. $this->assertChaqueTexteTientEntreLesMarges($page)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_de_reglement_passe_a_la_ligne_entre_deux_mots_jamais_au_milieu_d_un_mot`

- **Ligne** : 1225
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturePdfGenerator::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertSame(100, mb_strlen($virement))
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturePdfGeneratorTest::ticketDeLaCaisse() → TestCase::ouvrirUneSociete()
3. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
4. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
5. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
6. $this->assertSame(['CB-TRX-4521', 'CHQ', '1234567', 'BNP', 'PARIBAS', ...explode(' ', $virement), 'AV-LYON1-2026-000001'], $motsImprimes)
7. $this->assertGreaterThan(1, $lignes->filter(fn (string $ligne): bool => str_contains($virement, $ligne))->count())
8. $this->assertLessThan($montant['x'], $colonne->max(fn (array $texte): float => $texte['x'] + $texte['largeur']))
9. $this->assertSame(['Restant dû à l\'émission', '0,00 €'], $this->reglementsImprimes($ticket)[5])
10. $this->assertSame([], array_map(fn (array $texte): string => sprintf('%s (de %.2f à %.2f points)', $texte['texte'], $texte['x'], $texte['x'] + $texte['largeur']), $horsDesMarges)) ⟵ TestCase::assertChaqueTexteTientEntreLesMarges()
11. $this->assertChaqueTexteTientEntreLesMarges($page)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_bande_des_totaux_ne_se_coupe_jamais_entre_deux_pages`

- **Ligne** : 1271
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturePdfGenerator::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturePdfGeneratorTest::ticketDeLaCaisse() → TestCase::ouvrirUneSociete()
2. $this->assertCount(1, $pageDe('NET À PAYER'))
3. $this->assertSame($pageDe('NET À PAYER'), $pageDe($texte), $texte)
4. $this->assertNotEmpty($pied, $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
5. $this->assertGreaterThan(max($pied) + 3 * 72 / 25.4, min($corps), $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
6. $this->assertLessThan(min($pied), $this->texte($page, fn (string $texte): bool => $texte === $numero)['y'], $numero) ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes()
7. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::assertLePiedEstSousLesLignes() → FacturePdfGeneratorTest::texte()
8. $this->assertLePiedEstSousLesLignes($pages[$pageDe('NET À PAYER')[0]], $this->textesDuPied($this->compacte($this->rendu($ticket))), 'Page '.($pageDe('NET À PAYER')[0] + 1).' sur '.count($pages))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_le_devis_et_un_document_sans_reglement_gardent_leurs_totaux_a_la_meme_place`

- **Ligne** : 1296
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($client, $article)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $sansReglement->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), $client, $article)` ; `app(FacturePdfGenerator::class)` ; `app(AvoirPdfGenerator::class)` ; `app(DevisPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturePdfGeneratorTest::ticketDeLaCaisse() → TestCase::ouvrirUneSociete()
2. $this->assertNotEmpty($trouves, 'Texte introuvable sur la page.') ⟵ FacturePdfGeneratorTest::texte()
3. $this->assertSame($attendues, $colonnes(app(FacturePdfGenerator::class)->generer($sansReglement)->output()))
4. $this->assertSame($attendues, $colonnes(app(AvoirPdfGenerator::class)->generer($avoir)->output()))
5. $this->assertSame($attendues, $colonnes(app(DevisPdfGenerator::class)->generer($devis->load('client', 'lignes', 'magasin'))->output()))
6. $this->assertStringNotContainsString('Règlements', app(AvoirPdfGenerator::class)->html($avoir))
7. $this->assertStringNotContainsString('Règlements', app(FacturePdfGenerator::class)->html($sansReglement))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
