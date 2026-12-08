# `tests/Feature/Filament/FacturesAEncaisserTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (12)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 83 ; sorts : adapter 12

## `test_une_facture_rouverte_par_une_contre_passation_apparait_avec_son_badge`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `proprietaireDe()`, `responsableDeTest()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)` ; `app(ContrePasserPaiementAction::class)` ; `->handle($proprietaire, $virement, 'Virement jamais reçu')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertSee('1 facture à encaisser')
3. ->assertDontSee($rouverte->numero)
4. $alerte->assertSeeInOrder(['À surveiller', '2 factures à encaisser', '170,00 € restant dû, dont 1 dont un paiement a été contre-passé.', $jamaisReglee->numero, 'Atelier Martin', '50,00 €', $rouverte->numero, 'Garage Durand', '120,00 €', 'Paiement contre-passé', 'Voir toutes les factures à encaisser',])
5. $this->assertSame(1, substr_count($alerte->html(), 'Paiement contre-passé'))
6. $this->assertSame(UrgenceAFaire::Rouge, $this->aEncaisser($proprietaire, $magasin)?->urgence)
7. $this->assertSame(StatutFacture::Emise, $rouverte->fresh()->statut)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_payee_ou_un_brouillon_n_apparait_pas`

- **Ligne** : 87
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Produit` ; aides : `magasin()`, `proprietaireDe()`, `responsableDeTest()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, Client::factory()->professionnel()->create(['nom' => 'Brasserie Petit']), [ ['produit_id' => Produit::factory()->create(['prix_ven…` ; `Livewire::test(AFaireApercu::class)` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $alerte->assertSeeInOrder(['1 facture à encaisser', '50,00 € restant dû', $due->numero])
3. ->assertDontSee(['Garage Durand', $payee->numero, 'Brasserie Petit'])
4. ->assertSee(htmlspecialchars(FactureResource::urlDesFacturesAEncaisser()), escape: false)
5. $this->assertSame(FactureResource::getUrl('view', ['record' => $due]), $this->aEncaisser($proprietaire, $magasin)?->url)
6. ->assertCanSeeTableRecords([$due])
7. ->assertCanNotSeeTableRecords([$payee, $brouillon])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_et_le_responsable_voient_toutes_les_factures_du_magasin`

- **Ligne** : 118
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `membre()`, `facture()`, `responsableDeTest()`, `proprietaireDe()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([2, $aSurveiller, $bouton, FactureResource::urlDesFacturesAEncaisser()], [$chose?->nombre, $chose?->aSurveiller, $chose?->bouton, $chose?->url])
3. ->assertSeeInOrder(['2 factures à encaisser', '170,00 € restant dû', $deLEquipe->numero, $duResponsable->numero])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_voit_l_alerte_que_s_il_voit_toutes_les_factures`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `facture()`, `responsableDeTest()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($this->aEncaisser($voitTout, $magasin)?->aSurveiller)
3. ->assertSeeInOrder(['À surveiller', '1 facture à encaisser', $facture->numero])
4. $this->assertNull($this->aEncaisser($neVoitQueLesSiennes, $magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_qui_ne_peut_pas_ouvrir_la_liste_des_factures_n_a_pas_l_alerte`

- **Ligne** : 160
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `facture()`, `responsableDeTest()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(FactureResource::urlDesFacturesAEncaisser())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertNull($this->aEncaisser($administrateur, $magasin))
3. ->assertForbidden()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_qui_encaisse_voit_ses_factures_a_encaisser_meme_sans_contre_passer`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `membre()`, `facture()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($vendeur->can(PermissionRegistry::PAIEMENT_CONTRE_PASSER))
3. $this->assertSame([1, false, 'Encaisser', FactureResource::getUrl('view', ['record' => $sienne])], [$chose?->nombre, $chose?->aSurveiller, $chose?->bouton, $chose?->url])
4. ->assertSeeInOrder(['1 facture à encaisser', '50,00 € restant dû', $sienne->numero, 'Client du vendeur'])
5. ->assertDontSee([$duResponsable->numero, 'Atelier Martin', '170,00 €'])
6. $this->assertNull($this->aEncaisser($observateur, $magasin))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_autorise_a_contre_passer_ne_voit_que_ses_factures`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `membre()`, `facture()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['1 facture à encaisser', '50,00 € restant dû', $sienne->numero, 'Client du vendeur'])
3. ->assertDontSee([$duResponsable->numero, 'Client du responsable', '170,00 €'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_qui_voit_celles_de_toute_l_equipe_les_voit_toutes_s_il_peut_ouvrir_leur_liste`

- **Ligne** : 219
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `membre()`, `facture()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)` ; `$this->get(FactureResource::urlDesFacturesAEncaisser())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['2 factures à encaisser', '170,00 € restant dû', $sienne->numero, $duResponsable->numero])
3. $this->assertNull($this->aEncaisser($sansLaListe, $magasin))
4. ->assertForbidden()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_de_cabinet_ne_voit_rien_de_l_a_faire`

- **Ligne** : 242
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `membre()`, `facture()`, `responsableDeTest()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(Dashboard::getUrl())` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertTrue($collaborateur->can(PermissionRegistry::FACTURE_VIEW_TOUTES))
5. $this->assertFalse(AFaireApercu::canView())
6. $this->assertSame(['a_faire' => [], 'a_surveiller' => []], ChosesAFaireDuMagasin::pour($collaborateur, $magasin))
7. ->assertOk()
8. ->assertDontSee('factures à encaisser')
9. ->assertDontSee($deLEquipe->numero)
10. ->assertCanSeeTableRecords([$deLEquipe, $duResponsable])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retard_se_compte_a_part`

- **Ligne** : 264
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `proprietaireDe()`, `responsableDeTest()`, `facture()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $alerte->assertSeeInOrder(['2 factures à encaisser', '170,00 € restant dû, dont 1 en retard (50,00 €).', $enRetard->numero, '31/10/2026', $aLHeure->numero, '19/11/2026',])
3. $this->assertSame([UrgenceAFaire::Rouge, '2026-10-31'], [$chose?->urgence, $chose?->date])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_restant_du_se_calcule_en_centimes_sans_somme_sql`

- **Ligne** : 293
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `proprietaireDe()`, `responsableDeTest()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $alerte->assertSeeInOrder(['3 factures à encaisser', '30,50 € restant dû'])
3. $this->assertNotEmpty($requetes)
4. $this->assertDoesNotMatchRegularExpression('/sum\((?![^)]*quantite)/i', $sql)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_alerte_reste_visible_dans_un_magasin_en_lecture_seule`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `membre()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(AFaireApercu::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FacturesAEncaisserTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($vendeur->can(PermissionRegistry::PAIEMENT_CREER))
3. $this->assertSame([false, 'Voir'], [$chose?->aSurveiller, $chose?->bouton])
4. $this->assertStringContainsString((string) $magasin->fresh()->motifDeLectureSeule(), (string) $chose?->precision)
5. ->assertSeeInOrder(['1 facture à encaisser', $sienne->numero])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
