# `tests/Feature/Filament/ClotureCaissePersonnelleResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (7)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 71 ; sorts : adapter 7

## `test_un_vendeur_sans_permission_de_cloture_peut_quand_meme_fermer_sa_caisse`

- **Ligne** : 38
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->callAction('fermer_ma_caisse')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($vendeur->can(PermissionRegistry::CLOTURE_CAISSE_GERER), 'Prérequis du test : le vendeur ne doit pas avoir la permission de clôturer la journée.')
3. ->assertActionVisible('fermer_ma_caisse')
4. $this->assertSame(1, $releve->nombre_ventes)
5. $this->assertSame('60.00', $releve->total_ttc)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_voit_que_ses_propres_releves`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurA)` ; `$this->actingAs($vendeurB)` ; `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->callAction('fermer_ma_caisse')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$releveB])
3. ->assertCanNotSeeTableRecords([$releveA])
4. ->assertCanSeeTableRecords([$releveA, $releveB])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_releve_montre_le_vendu_l_encaisse_par_mode_le_credit_d_avoir_et_le_reste_du`

- **Ligne** : 107
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->vendreAuComptoir($martin, 30)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $martin, [['ligne_facture_id' => $ticketRepris->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(FermerSaCaisseAction::class)` ; `->handle($vendeur, $vendeur)` ; `$this->vendreAuComptoir($martin, 60)` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(['nom' => 'Durand']), [['produit_id' => $pr…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $page->assertSee('TTC vendu : 105,00 € (2 ventes)')
3. ->assertSeeHtml('Encaissé : <span class="piliqi-encaisse">')
4. ->assertSeeHtmlInOrder(['<abbr class="piliqi-encaisse__mode" title="Espèces">ESP</abbr>', '<span class="piliqi-encaisse__montant">30,00 €</span>'])
5. ->assertDontSeeHtml('piliqi-encaisse__total')
6. ->assertSee('Crédit d\'avoir utilisé : 30,00 €')
7. ->assertSee('Reste dû : 45,00 €')
8. ->assertTableColumnStateSet('total_ttc', '105.00', $releve->getKey())
9. ->assertTableColumnStateSet('encaisse', ClotureCaissePersonnelleResource::encaisseParMode($releve), $releve->getKey())
10. ->assertSeeHtmlInOrder(['<abbr class="piliqi-encaisse__mode" title="Espèces">ESP</abbr>', '<span class="piliqi-encaisse__montant">30,00 €</span>'])
11. ->assertDontSeeHtml('piliqi-encaisse__total')
12. ->assertDontSee('Par mode de paiement')
13. ->assertTableColumnStateSet('credit_avoir', '30.00', $releve->getKey())
14. ->assertTableColumnStateSet('reste_du', '45.00', $releve->getKey())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_encaisse_en_deux_modes_s_ecrit_une_ligne_par_mode_dans_l_ordre_fixe_puis_le_total`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(EnregistrerVenteCaisseAction::class)` ; `->handle($vendeur, Client::query()->where('est_comptoir', true)->sole(), [['produit_id' => $produit->id, 'quantite' => 1]], new ReglementComptant([ n…` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->mountAction('fermer_ma_caisse')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeHtmlInOrder($enOrdre)
3. ->assertSeeHtmlInOrder($enOrdre)
4. ->assertDontSee('Carte bancaire :')
5. ->assertDontSee('CB : carte bancaire')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_menu_s_appelle_les_caisses_sauf_pour_qui_ne_voit_que_sa_caisse`

- **Ligne** : 188
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()`, `responsableDeTest()`, `administrateur()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListClotureCaissePersonnelles::class)` ; `$this->get(ClotureCaissePersonnelleResource::getUrl('index', tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame($libelle, ClotureCaissePersonnelleResource::getNavigationLabel(), $compte->name)
5. $this->assertSame($libelle, Livewire::test(ListClotureCaissePersonnelles::class)->instance()->getTitle(), $compte->name)
6. ->assertOk()
7. ->assertSeeText($libelle)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_sans_vente_n_a_pas_fermer_ma_caisse_mais_ferme_celle_d_un_vendeur_s_il_peut_cloturer`

- **Ligne** : 218
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptoir(Client::factory()->create(), 12)` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `->callAction('fermer_la_caisse_d_un_vendeur', ['vendeur_id' => $vendeur->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('fermer_ma_caisse')
3. ->assertActionHidden('fermer_la_caisse_d_un_vendeur')
4. ->assertActionHidden('fermer_ma_caisse')
5. ->assertNotified('Caisse de Paul fermée')
6. $this->assertSame([(int) $vendeur->id, (int) $administrateur->id, ModeFermetureCaisse::Responsable, 1], [(int) $releve->vendeur_id, (int) $releve->fermee_par, $releve->mode_fermeture, $releve->nombre_ventes])
7. $this->assertFalse($administrateur->tientUneCaisseDans($magasin))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_caisses_ouvertes_s_affichent_en_tete_de_la_page_des_caisses`

- **Ligne** : 251
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `administrateur()`, `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreAuComptoir(Client::factory()->create(), 12)` ; `$this->get(ClotureCaissePersonnelleResource::getUrl('index', tenant: $magasin))` ; `Livewire::test(CaissesOuvertesDeLEquipeApercu::class)` ; `$this->get(ClotureCaisseResource::getUrl('index', tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertSeeText('Les caisses')
6. ->assertSeeLivewire(CaissesOuvertesDeLEquipeApercu::class)
7. ->assertSee('Fermées automatiquement à la clôture de la journée : Paul')
8. ->assertOk()
9. ->assertSeeText('Ma caisse')
10. ->assertDontSeeLivewire(CaissesOuvertesDeLEquipeApercu::class)
11. $this->assertFalse(CaissesOuvertesDeLEquipeApercu::canView(), $compte->name)
12. ->assertOk()
13. ->assertDontSeeLivewire(CaissesPersonnellesOuvertesApercu::class)
14. ->assertOk()
15. ->assertSeeLivewire(CaissesPersonnellesOuvertesApercu::class)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
