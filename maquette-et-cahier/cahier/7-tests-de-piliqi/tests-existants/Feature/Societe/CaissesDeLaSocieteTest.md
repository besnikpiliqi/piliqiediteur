# `tests/Feature/Societe/CaissesDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (9)
- **Objet** : Espace de la société : « À faire », caisses et factures à encaisser.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 62 ; sorts : adapter 9

## `test_le_proprietaire_voit_les_releves_et_les_caisses_ouvertes_de_chaque_magasin`

- **Ligne** : 43
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `vendeurQuiVend()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($paul, $paul)` ; `app(CaissesDeLaSociete::class)` ; `Livewire::test(LesCaisses::class)` ; `->set('jour', '2026-10-08')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[$lyon->id, [], [['Paul', '12.00']]], [$paris->id, ['Jeanne'], []]], array_map(fn (array $magasin): array => [$magasin['magasin']->id, $magasin['caisses_ouvertes'], $magasin['releves']->map(fn ($releve): array => [$releve->vendeur_nom, $releve->total_ttc])->all()], $caisses),)
3. ->assertSeeInOrder(['Lyon', 'Caisses encore ouvertes : aucune.', 'Paul', 'Fermée par le vendeur', '12,00 €', 'Paris', 'Caisses encore ouvertes : Jeanne.', 'Aucun relevé de caisse fermé le 09/10/2026.'])
4. ->assertSee(ClotureCaissePersonnelleResource::getUrl('index', panel: 'app', tenant: $lyon))
5. ->assertSee('Aucun relevé de caisse fermé le 08/10/2026.')
6. ->assertDontSee('12,00 €')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_encaisse_s_ecrit_une_ligne_par_mode_abrege_puis_le_total_quand_il_y_en_a_plusieurs`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `vendeurQuiVend()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(EnregistrerVenteCaisseAction::class)` ; `->handle($jeanne, Client::query()->where('est_comptoir', true)->sole(), $this->lignes(48), new ReglementComptant([ new PartDeReglement(ModePaiement::…` ; `app(FermerSaCaisseAction::class)` ; `->handle($paul, $paul)` ; `->handle($jeanne, $jeanne)` ; `Livewire::test(LesCaisses::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeHtmlInOrder(['Jeanne', '<abbr class="piliqi-encaisse__mode" title="Espèces">ESP</abbr>', '<span class="piliqi-encaisse__montant">18,00 €</span>', '<abbr class="piliqi-encaisse__mode" title="Carte bancaire">CB</abbr>', '<span class="piliqi-encaisse__montant">30,00 €</span>', '<span class="piliqi-encaisse__mode piliqi-encaisse__total">Total</span>', '<span class="piliqi-encaisse__montant piliqi-encaisse__total">48,00 €</span>', 'Paul', '<abbr class="piliqi-encaisse__mode" title="Espèces">ESP</abbr>', '<span class="piliqi-encaisse__montant">12,00 €</span>',])
3. ->assertDontSee('Carte bancaire :')
4. ->assertDontSee('par mode')
5. $this->assertSame(1, substr_count(Livewire::test(LesCaisses::class)->html(), 'piliqi-encaisse__mode piliqi-encaisse__total'), 'Le relevé de Paul, d\'un seul mode, n\'a pas de ligne « Total ».')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_voit_que_les_magasins_de_sa_selection_ou_il_voit_les_releves_de_toute_l_equipe`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `vendeurQuiVend()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CaissesDeLaSociete::class)` ; `Livewire::test(LesCaisses::class)` ; `$this->get(LesCaisses::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id], array_map(fn (array $magasin): int => $magasin['magasin']->id, app(CaissesDeLaSociete::class)->pour($administrateur, Calendrier::deParis()->aujourdhui())))
3. ->assertSee('Caisses encore ouvertes : Paul.')
4. ->assertDontSee(['Paris Opéra', 'Jeanne Roux', 'Nice Étoile', 'Luc Morel'])
5. $this->assertFalse(LesCaisses::canAccess())
6. ->assertForbidden()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_magasins_d_une_autre_societe_n_y_figurent_jamais`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `vendeurQuiVend()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CaissesDeLaSociete::class)` ; `Livewire::test(LesCaisses::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([$lyon->id], array_map(fn (array $magasin): int => $magasin['magasin']->id, app(CaissesDeLaSociete::class)->pour($proprietaire, Calendrier::deParis()->aujourdhui())))
4. ->assertSee(['Lyon', 'Caisses encore ouvertes : Paul.'])
5. ->assertDontSee(['Bordeaux', 'Inès'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_magasin_rien_ne_se_lit_des_caisses`

- **Ligne** : 163
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `vendeurQuiVend()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($paul, $paul)` ; `app(CaissesDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], app(CaissesDeLaSociete::class)->pour($aveugle, Calendrier::deParis()->aujourdhui()))
3. $this->assertSame([], array_values(array_filter($lectures, fn (string $sql): bool => preg_match('/from "(factures|paiements|clotures_caisse_personnelles)"/', $sql) === 1)))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_lecture_ne_rend_que_les_champs_du_releve`

- **Ligne** : 185
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur)` ; `app(CaissesDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['magasin', 'calendrier', 'journee', 'caisses_ouvertes', 'releves'], array_keys($caisses))
3. $this->assertSame('2026-10-09', $caisses['journee'])
4. $this->assertSame(['vendeur_nom', 'periode_debut', 'jusqu_au', 'cloturee_a', 'mode_fermeture', 'fermee_par_nom', 'nombre_ventes', 'total_ht', 'total_tva', 'total_ttc', 'encaissements', 'credit_avoir', 'reste_du'], array_keys($releve->getAttributes()),)
5. $this->assertSame([], $releve->getRelations())
6. $this->assertStringNotContainsString($absent, $lu)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_ou_un_compte_de_cabinet_n_ouvre_pas_la_page`

- **Ligne** : 210
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `membre()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(LesCaisses::getUrl(panel: 'societe', tenant: $magasin->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse(LesCaisses::canAccess(), $compte->name)
5. ->assertForbidden()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_livewire_forgee_ne_montre_aucun_magasin_hors_de_la_portee`

- **Ligne** : 229
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `vendeurQuiVend()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($jeanne, $jeanne)` ; `Livewire::test(LesCaisses::class)` ; `->set('jour', $jour)` ; `->call($methode, $paris->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSee('Lyon')
4. ->assertDontSee(['Paris Opéra', 'Jeanne Roux', $paris->uuid, 'Bordeaux', $ailleurs->uuid])
5. $this->assertThrows(fn () => Livewire::test(LesCaisses::class)->call($methode, $paris->getKey()), MethodNotFoundException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_reste_consultable_dans_une_societe_en_lecture_seule`

- **Ligne** : 248
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `vendeurQuiVend()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($paul, $paul)` ; `$this->get(LesCaisses::getUrl(panel: 'societe', tenant: $magasin->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSeeInOrder(['Lyon', 'Paul', '12,00 €'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
