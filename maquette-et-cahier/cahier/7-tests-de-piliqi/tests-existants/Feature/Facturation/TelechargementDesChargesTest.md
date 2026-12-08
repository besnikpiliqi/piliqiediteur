# `tests/Feature/Facturation/TelechargementDesChargesTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (11)
- **Objet** : Téléchargement des documents par période.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 117 ; sorts : adapter 11

## `test_les_charges_se_choisissent_par_leur_mois_de_tva_validees_seulement_ou_toutes`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([['Charge : Loyer, TVA de mai 2026, validée', 'Lyon (LYON)', 'L-05', '02/05/2026', 'Bailleur de Lyon', 120000]], self::lues($documents->trouver($this->proprietaire, [$this->lyon, $this->paris], '2026-05-10', '2026-05-12', $charges, OrigineDesAchats::Toutes)), 'Par défaut, les charges validées des magasins, du mois que la période touche.',)
5. $this->assertSame([['Charge : Loyer, TVA de mai 2026, à valider', 'Toute la société', 'Q-05', '02/05/2026', 'SCI des Halles', 144000], ['Charge : Loyer, TVA de mai 2026, validée', 'Lyon (LYON)', 'L-05', '02/05/2026', 'Bailleur de Lyon', 120000],], self::lues($documents->trouver($this->proprietaire, [$this->lyon, $this->paris], '2026-05-01', '2026-05-31', $charges, OrigineDesAchats::Toutes, charges: new ChoixDesCharges($this->societe, true))), 'Toutes les charges, celles de « Toute la société » d\'abord.',)
6. $this->assertSame([['Charge : Fournitures, TVA de mars 2026, renvoyée au client', 'Lyon (LYON)', 'F-1', '10/03/2026', 'Papeterie du centre', 12000], ['Charge : Électricité, TVA d\'avril 2026, pièce sans chiffres', 'Paris (PARIS)', 'E-04', '03/04/2026', 'EDF', 0],], self::lues($documents->trouver($this->proprietaire, [$this->lyon, $this->paris], '2026-03-31', '2026-04-01', $charges, OrigineDesAchats::Toutes, charges: new ChoixDesCharges(null, true))), 'Une période du 31 mars au 1er avril touche les deux mois.',)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_charges_ne_se_proposent_qu_a_qui_voit_les_charges_et_telecharge_les_documents`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `administrateur()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaire, $lien, [...$lien->autorisations(), PermissionRegistry::DOCUMENTS_TELECHARGER], null)` ; `app(TenantContext::class)` ; `->handle($this->proprietaire, $lien->refresh(), array_values(array_diff($lien->autorisations(), [PermissionRegistry::CHARGES_VALIDER])), null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (21) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertTrue($charges($this->proprietaire, $this->lyon))
5. $this->assertTrue($documents()->telechargeLesChargesDeLaSociete($this->proprietaire, $this->societe))
6. $this->assertTrue($charges($administrateur, $this->lyon), 'Un administrateur qui a les deux cases dans Lyon.')
7. $this->assertFalse($documents()->peutTelechargerDans($administrateur, $this->paris), 'Paris n\'est pas de sa portée.')
8. $this->assertTrue($documents()->telechargeLesChargesDeLaSociete($administrateur, $this->societe))
9. $this->assertFalse($charges($sansLesCharges, $this->lyon), 'Sans « Charges : ajouter », aucune charge.')
10. $this->assertFalse($documents()->telechargeLesChargesDeLaSociete($sansLesCharges, $this->societe))
11. $this->assertTrue($charges($responsable, $this->lyon))
12. $this->assertFalse($documents()->telechargeLesChargesDeLaSociete($responsable, $this->societe), 'Un responsable n\'a jamais les charges de « Toute la société ».')
13. $this->assertFalse($charges($this->membre($this->lyon, RoleMagasin::Responsable, [PermissionRegistry::CHARGES_AJOUTER]), $this->lyon), 'Sans l\'autorisation de télécharger, aucun type.')
14. $this->assertFalse($charges($this->membre($this->lyon, RoleMagasin::Vendeur, [PermissionRegistry::DOCUMENTS_TELECHARGER]), $this->lyon), 'Un vendeur ne voit jamais les charges.')
15. $this->assertFalse($charges($this->collaborateur, $this->lyon), 'Le téléchargement n\'est jamais accordé au cabinet par défaut.')
16. $this->assertTrue($charges($this->collaborateur->refresh(), $this->lyon))
17. $this->assertTrue($documents()->telechargeLesChargesDeLaSociete($this->collaborateur, $this->societe))
18. $this->assertFalse($charges($this->collaborateur->refresh(), $this->lyon), 'Sans « Charges : voir, ajouter, saisir et valider », plus de charges.')
19. $this->assertFalse($documents()->telechargeLesChargesDeLaSociete($this->collaborateur, $this->societe))
20. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
21. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_zip_range_chaque_piece_dans_le_dossier_charges_sous_son_nom_et_numerote_les_doublons`

- **Ligne** : 167
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(ht: '50.00', champs: ['fournisseur' => 'SCI des Halles', 'magasin' => '']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(ht: '60.00', champs: ['fournisseur' => 'SCI des Halles', 'magasin' => '']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(ht: '70.00', champs: ['fournisseur' => 'Nettoyage / Vitres', 'numero_piece' => 'N:7…` ; `$this->demander($this->proprietaire, FormatDuTelechargement::Zip, '2026-05-01', '2026-05-31')` ; `$this->lireLeZip($telechargement)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(StatutDuTelechargement::Pret, $telechargement->statut)
5. $this->assertSame(5, $telechargement->nombre_documents, 'Les cinq charges de mai, la charge sans pièce comprise.')
6. $this->assertTrue($zip->open(Storage::disk(PreparerLeTelechargementDesDocumentsJob::DISQUE)->path((string) $telechargement->chemin))) ⟵ TelechargementDesChargesTest::lireLeZip()
7. $this->assertSame(['Charges/2026-05 Loyer SCI des Halles Q-05.pdf', 'Charges/2026-05 Loyer SCI des Halles.pdf', 'Charges/2026-05 Loyer SCI des Halles (2).pdf', 'Charges/2026-05 Loyer Bailleur de Lyon L-05.pdf',], array_keys($fichiers), 'La charge sans pièce n\'a rien dans le ZIP.')
8. $this->assertSame(Storage::disk(PiecesDesCharges::DISQUE)->get($piece->chemin), $fichiers['Charges/2026-05 Loyer SCI des Halles.pdf'], 'La pièce telle qu\'elle a été enregistrée.')
9. $this->assertEqualsCanonicalizing(PieceDeCharge::query()->withoutGlobalScopes()->whereIn('charge_id', [$this->charges['loyer_societe']->getKey(), $this->charges['loyer_lyon']->getKey(), $sansNumero->getKey(), $memeNom->getKey()])->pluck('id')->all(), $telechargement->piecesDeChargeContenues(),)
10. $this->assertNotNull($sansPiece->getKey())
11. $this->assertEquals(['magasins' => ['LYON'], 'charges_de_la_societe' => true, 'toutes_les_charges' => true, 'types' => ['charges'], 'nombre_documents' => 5], array_intersect_key($entree->nouvelles_valeurs ?? [], array_flip(['magasins', 'charges_de_la_societe', 'toutes_les_charges', 'types', 'nombre_documents'])))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_zip_qui_ne_choisit_que_des_charges_sans_piece_est_refuse_clairement_a_la_demande`

- **Ligne** : 195
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(ht: '70.00', champs: ['fournisseur' => 'Nettoyage du centre', 'numero_piece' => 'N-…` ; `app(DocumentsDeLaPeriode::class)` ; `app(TenantContext::class)` ; `$this->demanderCes($this->proprietaire, FormatDuTelechargement::Zip, [$cle])` ; `$this->demanderCes($this->proprietaire, FormatDuTelechargement::Csv, [$cle])` ; `$this->demanderCes($this->proprietaire, FormatDuTelechargement::Zip, [$cle, 'charges:'.$this->lyon->getKey().':'.$this->charges['loyer_lyon']->getKey…` ; `$this->lireLeZip($avecUneAutre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([['L-05', false], ['N-7', true]], array_map(fn (DocumentTrouve $document): array => [$document->numero, $document->pieceManquante], $trouvees), 'La liste propose la charge sans pièce, marquée « Pièce manquante ».')
5. $this->assertThrows(fn () => $this->demanderCes($this->proprietaire, FormatDuTelechargement::Zip, [$cle]), AucunePieceDeChargeAServirException::class, AucunePieceDeChargeAServirException::MESSAGE,)
6. $this->assertSame(0, TelechargementDeDocuments::query()->withoutGlobalScopes()->count(), 'Rien n\'est demandé ni préparé.')
7. $this->assertSame(StatutDuTelechargement::Pret, $this->demanderCes($this->proprietaire, FormatDuTelechargement::Csv, [$cle])->statut, 'Le récapitulatif CSV la liste.')
8. $this->assertSame(StatutDuTelechargement::Pret, $avecUneAutre->statut, 'Avec une charge qui a sa pièce, le ZIP se prépare.')
9. $this->assertSame(['Charges/2026-05 Loyer Bailleur de Lyon L-05.pdf'], array_keys($this->lireLeZip($avecUneAutre)))
10. $this->assertTrue($zip->open(Storage::disk(PreparerLeTelechargementDesDocumentsJob::DISQUE)->path((string) $telechargement->chemin))) ⟵ TelechargementDesChargesTest::lireLeZip()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_bloquee_pendant_la_preparation_clot_le_zip_par_un_refus_clair_sans_nouvelle_tentative`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-05-21 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderCes($this->proprietaire, FormatDuTelechargement::Zip, [$cle])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([StatutDuTelechargement::Echec, AucunePieceDeChargeAServirException::MESSAGE, null], [$telechargement->statut, $telechargement->motif_echec, $telechargement->chemin], 'La pièce analysée de nouveau est bloquée : la demande échoue pour ce motif, sans erreur qui la ferait reprendre.')
5. $this->assertSame([], Storage::disk(PreparerLeTelechargementDesDocumentsJob::DISQUE)->allFiles())
6. $this->assertTrue(PieceDeCharge::query()->withoutGlobalScopes()->where('charge_id', $this->charges['loyer_lyon']->getKey())->whereNotNull('bloquee_le')->exists())
7. Notification::assertSentTo($this->proprietaire, AvisDuTelechargementDesDocuments::class, fn (AvisDuTelechargementDesDocuments $avis): bool => $avis->telechargement->is($telechargement))
8. $this->assertSame([], EntreeAudit::query()->withoutGlobalScopes()->where('action', ActionAuditee::DocumentsTelecharges->value)->pluck('id')->all(), 'Aucun téléchargement n\'est inscrit au journal d\'audit.')
9. $this->assertThrows(fn () => $this->demanderCes($this->proprietaire, FormatDuTelechargement::Zip, [$cle]), AucunePieceDeChargeAServirException::class, AucunePieceDeChargeAServirException::MESSAGE,)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_csv_liste_chaque_charge_par_taux_avec_ses_colonnes_et_la_piece_manquante`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(ht: '70.00', champs: ['fournisseur' => 'Nettoyage du centre', 'numero_piece' => 'N-…` ; `app(DocumentsDeLaPeriode::class)` ; `app(RecapitulatifDesDocuments::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(implode(';', RecapitulatifDesDocuments::COLONNES), $lignes[0])
5. $this->assertContains('Charge;Toute la société;Q-05;02/05/2026;SCI des Halles;;Saisie du client;;;20;1200,00;240,00;1440,00;;;2026-05;Loyer;;240,00;Non;À valider;;;', $lignes)
6. $this->assertContains('Charge;Lyon (LYON);L-05;02/05/2026;Bailleur de Lyon;;Saisie du client;;;20;1000,00;200,00;1200,00;;;2026-05;Loyer;;200,00;Non;Validée;Validée par le cabinet;20/05/2026;', $lignes)
7. $this->assertContains('Charge;Paris (PARIS);E-04;03/04/2026;EDF;;Saisie du client;;;;;;;;;2026-04;Électricité;;;Non;Pièce sans chiffres;;;', $lignes)
8. $this->assertContains('Charge;Lyon (LYON);N-7;02/05/2026;Nettoyage du centre;;Saisie du client;Manquante;;20;70,00;14,00;84,00;;;2026-05;Loyer;;14,00;Non;À valider;;;', $lignes, 'Une charge sans pièce : « Manquante ».')
9. $this->assertNotNull($sansPiece->getKey())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_responsable_ne_recoit_que_les_charges_de_son_magasin`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DocumentsDeLaPeriode::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(['Lyon (LYON)', 'Lyon (LYON)'], array_map(fn (DocumentTrouve $document): string => $document->magasin, $trouvees), 'Ni « Toute la société », ni Paris : seulement les deux charges de Lyon.')
5. $this->assertSame(['F-1', 'L-05'], array_map(fn (DocumentTrouve $document): string => $document->numero, $trouvees))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_charges_de_toute_la_societe_sont_refusees_a_qui_ne_les_telecharge_pas`

- **Ligne** : 275
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderLeTelechargementDesDocumentsAction::class)` ; `->handle($responsable, $this->societe, [], '2026-05-01', '2026-05-31', [TypeDeDocumentTelechargeable::Charges], OrigineDesAchats::Toutes, FormatDuTel…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->expectException(AuthorizationException::class)
5. $this->expectExceptionMessage(DemanderLeTelechargementDesDocumentsAction::REFUS_CHARGES_DE_LA_SOCIETE)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_se_ferme_quand_le_client_retire_les_charges_au_cabinet`

- **Ligne** : 286
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaire, $lien, [...$lien->autorisations(), PermissionRegistry::DOCUMENTS_TELECHARGER], null)` ; `app(TenantContext::class)` ; `$this->demander($this->collaborateur->refresh(), FormatDuTelechargement::Zip, '2026-05-01', '2026-05-31')` ; `$this->telechargerEnTantQue($this->collaborateur, $telechargement->lien())` ; `->handle($this->proprietaire, $lien->refresh(), array_values(array_diff($lien->autorisations(), [PermissionRegistry::CHARGES_VALIDER])), null)` ; `$this->telechargerEnTantQue($this->collaborateur->refresh(), $telechargement->lien())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(StatutDuTelechargement::Pret, $telechargement->statut)
5. ->assertOk()
6. ->assertForbidden()
7. ->assertSeeText(TelechargerLesDocumentsController::SANS_DROIT)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_de_charge_analysee_il_y_a_plus_de_24_heures_repasse_l_antivirus_qui_peut_fermer_le_lien`

- **Ligne** : 301
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-05-21 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander($this->proprietaire, FormatDuTelechargement::Zip, '2026-05-01', '2026-05-31')` ; `$this->telechargerEnTantQue($this->proprietaire, $telechargement->lien())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertForbidden()
6. ->assertSeeText(TelechargerLesDocumentsController::PIECE_BLOQUEE)
7. $this->assertTrue(PieceDeCharge::query()->withoutGlobalScopes()->whereIn('id', $telechargement->piecesDeChargeContenues())->whereNotNull('bloquee_le')->exists(), 'La pièce reconnue comme une menace est bloquée.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_charge_d_une_autre_societe_n_est_jamais_trouvee_ni_comptee`

- **Ligne** : 328
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-05-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaireDe($ailleurs), $ailleurs->societe, $this->saisie(champs: ['fournisseur' => 'Bailleur d\'ailleurs', 'numero_piece' =…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertNotContains('Bailleur d\'ailleurs', array_map(fn (DocumentTrouve $document): ?string => $document->tiers, $trouvees))
6. $this->assertSame(0, $documents->nombreEncoreVisibles($this->proprietaire, [$this->lyon], ['charges:0:'.$autre->getKey(), 'charges:'.$this->lyon->getKey().':'.$autre->getKey()], $this->societe), 'Une clé forgée vers la charge d\'une autre société ne désigne rien.')
7. $this->assertSame(0, $documents->nombreEncoreVisibles($this->proprietaireDe($ailleurs), [], ['charges:0:'.$this->charges['loyer_societe']->getKey()], $this->societe), 'Ni le propriétaire d\'une autre société.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
