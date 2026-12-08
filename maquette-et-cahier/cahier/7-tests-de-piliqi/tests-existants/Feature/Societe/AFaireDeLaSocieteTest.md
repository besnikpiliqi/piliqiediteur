# `tests/Feature/Societe/AFaireDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (4)
- **Objet** : Espace de la société : « À faire », caisses et factures à encaisser.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 25 ; sorts : adapter 4

## `test_le_proprietaire_lit_les_nombres_de_chaque_magasin_sans_nom_ni_numero`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `venteALExport()`, `achatEnBrouillon()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChosesAFaireDeLaSociete::class)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id => [['groupe' => 'preuves à fournir', 'nombre' => 2, 'montant' => null], ['groupe' => 'achat à valider', 'nombre' => 1, 'montant' => null], ['groupe' => 'pièce du fournisseur manquante', 'nombre' => 1, 'montant' => null],], $villeurbanne->id => [],], $nombres)
3. ->assertOk()
4. ->assertSee('2 preuves à fournir · 1 achat à valider · 1 pièce du fournisseur manquante')
5. ->assertSee(htmlspecialchars(Dashboard::getUrl(panel: 'app', tenant: $lyon)), escape: false)
6. ->assertDontSee('Acme Inc.')
7. ->assertDontSee($export->numero)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_lit_que_sa_portee_et_les_groupes_qu_il_voit`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `venteALExport()`, `achatEnBrouillon()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChosesAFaireDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id => [['groupe' => 'achat à valider', 'nombre' => 1, 'montant' => null], ['groupe' => 'pièce du fournisseur manquante', 'nombre' => 1, 'montant' => null],]], app(ChosesAFaireDeLaSociete::class)->parMagasin($administrateur))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_nombres_sont_isoles_entre_societes_et_sans_le_cabinet`

- **Ligne** : 106
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `venteALExport()`, `achatEnBrouillon()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChosesAFaireDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame([$lyon->id => []], app(ChosesAFaireDeLaSociete::class)->parMagasin($proprietaire))
6. $this->assertSame([], app(ChosesAFaireDeLaSociete::class)->parMagasin($collaborateur))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_visas_et_les_devis_a_transformer_se_comptent_dans_le_magasin_de_chaque_document`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(NoterLeVisaDuBordereauAction::class)` ; `->handle($auteur, $this->ticketDetaxe($auteur, '2026FR000000002'), '2026-10-20')` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle($auteur, $this->devisAccepte($auteur))` ; `->handle($auteur, $ticket, '2026-10-20')` ; `app(NoterBordereauDetaxeAction::class)` ; `->handle($auteur, $ticket, '2026FR000000004')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id => [['groupe' => 'visa de détaxe à noter', 'nombre' => 1, 'montant' => null], ['groupe' => 'brouillon de facture', 'nombre' => 1, 'montant' => null],], $villeurbanne->id => [['groupe' => 'visa de détaxe à noter', 'nombre' => 1, 'montant' => null], ['groupe' => 'devis à transformer', 'nombre' => 1, 'montant' => null],],], app(ChosesAFaireDeLaSociete::class)->parMagasin($proprietaire))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
