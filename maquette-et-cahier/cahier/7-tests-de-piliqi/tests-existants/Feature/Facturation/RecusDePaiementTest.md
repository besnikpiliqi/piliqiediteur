# `tests/Feature/Facturation/RecusDePaiementTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (18)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 117 ; sorts : adapter 18

## `test_un_encaissement_en_plusieurs_modes_donne_un_seul_recu_qui_dit_ce_qui_reste_du`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['RP-LYON1-2026-000001', NatureRecuPaiement::Encaissement, '2026-10-09', 'Ma Boutique'], [$recu->numero, $recu->nature, $recu->recu_le, $recu->emetteur()->nom])
3. $this->assertSame([['especes', '30.00', null], ['carte_bancaire', '20.00', 'CB-778899']], $recu->paiements->map(fn (Paiement $paiement): array => [$paiement->mode_paiement->value, $paiement->montant, $paiement->reference])->all())
4. $this->assertSame([[$facture->numero, '50.00', '0.00', '50.00']], self::documentsDu($recu))
5. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_saisi_dans_paiements_a_son_recu_avec_chaque_facture_reglee`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerPaiementAction::class)` ; `->handle(self::auteur(), $client, ['mode_paiement' => ModePaiement::Virement->value, 'montant' => '70.00', 'reference' => 'VIR-42', 'recu_le' => '202…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['2026-10-08', [[$premiere->numero, '60.00', '0.00', '0.00'], [$seconde->numero, '10.00', '0.00', '20.00']]], [$recu->recu_le, self::documentsDu($recu)])
3. $this->assertSame([$recu->id], Paiement::query()->pluck('recu_paiement_id')->map(fn (mixed $id): int => (int) $id)->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_paiement_recu_a_l_emission_n_a_pas_de_recu`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client (professionnel)` ; aides : `magasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon, ReglementComptant::horsDeLaCaisse([new PartDeReglement(ModePaiement::Cheque, 1000)]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([0, [null, null]], [RecuPaiement::query()->count(), Paiement::query()->orderBy('id')->pluck('recu_paiement_id')->all()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_contre_passation_a_son_recu_avec_le_credit_qu_elle_reimpute`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(ContrePasserPaiementAction::class)` ; `->handle(self::auteur(), $virement, 'Virement saisi deux fois', (string) Str::uuid())` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['RP-LYON1-2026-000002', [['virement', '-60.00', 'VIR-1']]], [$recu->numero, $recu->paiements->map(fn (Paiement $paiement): array => [$paiement->mode_paiement->value, $paiement->montant, $paiement->reference])->all()])
3. $this->assertSame([[$facture->numero, '-60.00', '60.00', '0.00']], self::documentsDu($recu))
4. $this->assertStringContainsString('Contre-passation de paiement', $texte)
5. $this->assertStringContainsString('Contre-passation du 09/10/2026', $texte)
6. $this->assertStringContainsString("<td class=\"mode\">Avoir</td>\n <td class=\"reference\"><span class=\"insecable\">{$avoir->numero}</span></td>", $texte)
7. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_bons_d_avoir_d_un_encaissement_figurent_sur_son_recu`

- **Ligne** : 198
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $comptoir, [['ligne_facture_id' => $premier->lignes->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([[$ticket->numero, '30.00', '20.00', '0.00']], self::documentsDu($recu))
3. $this->assertStringContainsString('Total encaissé', $texte)
4. $this->assertStringContainsString('Crédit d\'avoir imputé', $texte)
5. $this->assertStringContainsString($bon->numero, $texte)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pdf_du_recu_dit_tout_ce_qu_il_atteste`

- **Ligne** : 221
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RecuPaiementPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($attendu, $texte, $attendu)
3. $this->assertSame('recu-RP-LYON1-2026-000001.pdf', app(RecuPaiementPdfGenerator::class)->nomFichier($recu))
4. $this->assertCount(1, $pages)
5. $this->assertSame([], array_map(fn (array $texte): string => sprintf('%s (de %.2f à %.2f points)', $texte['texte'], $texte['x'], $texte['x'] + $texte['largeur']), $horsDesMarges)) ⟵ TestCase::assertChaqueTexteTientEntreLesMarges()
6. $this->assertChaqueTexteTientEntreLesMarges($pages[0])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_telechargements_donnent_le_meme_contenu_et_le_document_ne_change_jamais`

- **Ligne** : 245
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame($premier, self::texteDu($recu))
3. $this->assertStringContainsString('Ma Boutique', $premier)
4. $this->assertSame([[$facture->numero, '30.00', '0.00', '70.00']], self::documentsDu($recu))
5. $this->assertSame($pdfDeLaFactureAvant, app(FacturePdfGenerator::class)->html($facture->fresh()))
6. $this->assertSame(2, RecuPaiement::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_recu_ne_se_modifie_ni_ne_se_supprime`

- **Ligne** : 268
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('recus_paiement')` ; `DB::table('lignes_recu_paiement')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $recu->forceFill(['numero' => 'RP-X'])->save(), DonneeFiscaleInalterableException::class)
3. $this->assertThrows(fn () => $ligne->forceFill(['reste_du' => '0.00'])->save(), DonneeFiscaleInalterableException::class)
4. $this->assertThrows(fn () => $recu->delete(), DonneeFiscaleInalterableException::class)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('recus_paiement')->update(['numero' => 'RP-X'])), QueryException::class, 'recus_paiement : table en ajout seul, modification refusée')
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_recu_paiement')->delete()), QueryException::class, 'lignes_recu_paiement : table en ajout seul, suppression refusée')
7. $this->assertSame(['RP-LYON1-2026-000001', '70.00'], [$recu->fresh()->numero, $ligne->fresh()->reste_du])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_recu_part_par_e_mail_avec_son_pdf`

- **Ligne** : 288
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $recu, 'compta@atelier.fr', null, (string) Str::uuid())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutEnvoi::Envoye, 'recu_paiement', 'Reçu de paiement RP-LYON1-2026-000001 — Ma Boutique'], [$envoi->fresh()->statut, $envoi->document_type, $envoi->fresh()->objet])
3. Mail::assertSent(DocumentMail::class, function (DocumentMail $mail): bool { $pdf = $mail->attachments()[0]; return $mail->hasTo('compta@atelier.fr') && [$pdf->as, $pdf->mime] === ['recu-RP-LYON1-2026-000001.pdf', 'application/pdf'] && str_contains($mail->render(), 'Veuillez trouver ci-joint notre reçu RP-LYON1-2026-000001 pour votre paiement de 40,00 €') && str_contains($mail->render(), RecuPaiement::MENTION); })
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_envoi_du_recu_suit_les_regles_des_e_mails`

- **Ligne** : 315
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `proprietaireDe()`, `membre()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `app(EnvoyerDocumentAction::class)` ; `->handle($vendeur, $recu, 'client@exemple.fr', null, $jeton)` ; `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, array_values(array_diff(RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce), …` ; `(new EnvoyerDocumentJob($magasin->id, $envoi->id))` ; `->handle()` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($envoi->is($repete))
3. $this->assertSame([1, StatutEnvoi::Echec, EnvoyerDocumentJob::MOTIF_EXPEDITEUR_SANS_DROIT], [EnvoiDocument::query()->count(), $envoi->fresh()->statut, $envoi->fresh()->erreur])
4. Mail::assertNothingSent()
5. $this->assertThrows(fn () => app(EnvoyerDocumentAction::class)->handle(self::auteur(), $recu, 'client@exemple.fr', null, (string) Str::uuid()), VenteNonAutoriseeException::class)
6. $this->assertSame(1, EnvoiDocument::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ni_l_encaissement_ni_l_envoi_du_recu_ne_verrouille_une_ligne_en_ajout_seul`

- **Ligne** : 348
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnvoyerDocumentAction::class)` ; `->handle(self::auteur(), $recu, 'compta@atelier.fr', null, (string) Str::uuid())` ; `app(RecuPaiementPdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $verrous)
3. Mail::assertSent(DocumentMail::class, 1)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_recu_se_telecharge_par_qui_voit_le_paiement_et_part_chez_qui_envoie_le_document`

- **Ligne** : 389
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()`, `proprietaireDe()`, `membre()`, `collaborateurDuCabinetLie()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([$telecharge, $envoie], [$qui->can('view', $recu), $qui->can('envoyer', $recu)])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_vendeur_auteur_de_la_facture_n_envoie_pas_le_recu_d_un_encaissement_fait_par_un_autre`

- **Ligne** : 411
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `membre()`, `facture()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->can('envoyer', $facture->fresh()))
3. $this->assertSame([false, false], [$vendeur->can('view', $recu), $vendeur->can('envoyer', $recu)])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_de_la_facture_telecharge_le_recu_de_chaque_encaissement`

- **Ligne** : 428
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs(self::auteur())`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `->callInfolistAction('allocationsPaiement.0.telecharger_recuAction', 'telecharger_recu')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('RP-LYON1-2026-000001')
3. ->assertInfolistActionVisible('allocationsPaiement.0.telecharger_recuAction', 'telecharger_recu')
4. ->assertFileDownloaded('recu-RP-LYON1-2026-000001.pdf', contentType: 'application/pdf')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_titre_la_colonne_n_du_recu_et_dit_la_serie_seulement_avec_un_recu`

- **Ligne** : 449
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs(self::auteur())`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $prod…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(ViewFacture::class, ['record' => $payeeEnDeuxFois->getRouteKey()])` ; `Livewire::test(ViewFacture::class, ['record' => $payeeALEmission->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['N° du reçu', 'RP-LYON1-2026-000001', 'RP-LYON1-2026-000002', FactureResource::PHRASE_DES_RECUS])
3. ->assertSee('N° du reçu')
4. ->assertSee('Imprimé sur le document')
5. ->assertDontSee(FactureResource::PHRASE_DES_RECUS)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_de_la_facture_envoie_le_recu_d_un_encaissement_au_client`

- **Ligne** : 473
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs(self::auteur())`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `->callInfolistAction('allocationsPaiement.0.envoyer_recuAction', 'envoyer_recu', ['message' => 'Merci pour votre règlement.'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertInfolistActionVisible('allocationsPaiement.0.envoyer_recuAction', 'envoyer_recu')
3. ->assertHasNoInfolistActionErrors()
4. ->assertNotified('Envoi à compta@atelier.fr demandé : il part dans quelques secondes')
5. $this->assertSame(['recu_paiement', RecuPaiement::query()->sole()->id, 'compta@atelier.fr', StatutEnvoi::Envoye], [$envoi->document_type, (int) $envoi->document_id, $envoi->destinataire, $envoi->statut])
6. Mail::assertSent(DocumentMail::class, fn (DocumentMail $mail): bool => $mail->hasTo('compta@atelier.fr') && $mail->attachments()[0]->as === 'recu-RP-LYON1-2026-000001.pdf' && str_contains($mail->render(), 'Merci pour votre règlement.'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_recu_ne_se_propose_pas_par_e_mail_au_client_comptoir_sans_adresse`

- **Ligne** : 499
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs(self::auteur())`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertInfolistActionVisible('allocationsPaiement.0.telecharger_recuAction', 'telecharger_recu')
3. ->assertDontSeeHtml('allocationsPaiement.0.envoyer_recuAction')
4. ->assertSet('mountedInfolistActions', [])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_autre_magasin_ne_voit_pas_le_recu`

- **Ligne** : 518
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `facture()`, `ouvrirUnAutreMagasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($autre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RecusDePaiementTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([0, 0, false], [RecuPaiement::query()->count(), LigneRecuPaiement::query()->count(), self::responsableDeTest($autre)->can('view', $recu)])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
