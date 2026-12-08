# `tests/Feature/Charges/EcransDuCreditDeTvaTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (13)
- **Objet** : Charges et TVA de la société.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 150 ; sorts : adapter 13

## `test_le_proprietaire_indique_puis_modifie_son_credit_depuis_la_page_des_charges`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callAction('declarerLeCredit', ['periode' => '2026-11', 'solde' => '−1 250,00 €'])` ; `->callAction('modifierLeCredit', ['solde' => '-1 200,00'], ['credit' => (string) $credit->uuid])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee(TextesDuCreditDeTva::TITRE_DE_LA_SAISIE)
3. ->assertSee(TextesDuCreditDeTva::conseilDuBloc(false)['titre'])
4. ->assertSee(TextesDuCreditDeTva::conseilDuBloc(false)['texte'])
5. ->assertSee('Aucun crédit de TVA indiqué pour le moment')
6. ->assertActionVisible('declarerLeCredit')
7. ->assertActionEnabled('declarerLeCredit')
8. ->assertNotified('Crédit de TVA enregistré.')
9. $this->assertSame([-125000, '2026-11', ValideePar::Proprietaire], [$credit->solde, $credit->periode, $credit->saisi_comme])
10. $page->assertSee('-1 250,00 €')
11. ->assertSee('Non vérifié par un comptable')
12. ->assertSee('point de départ du report')
13. ->assertSee('Saisi par '.$this->proprietaire->name.' (propriétaire) le 15/12/2026.')
14. ->assertSeeHtml('data-message-de-la-tva="non_verifie"')
15. ->assertNotified('Crédit de TVA modifié.')
16. $this->assertSame(-120000, $credit->fresh()->solde)
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_solde_positif_ou_illisible_est_refuse_a_l_ecran`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `->callAction('declarerLeCredit', ['periode' => '2026-11', 'solde' => '125,00'])` ; `->callAction('declarerLeCredit', ['periode' => '2026-11', 'solde' => 'mille'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified(DeclarerUnCreditDeTvaAction::REFUS_POSITIF)
3. ->assertNotified('Écrivez le solde de la déclaration en euros, au centime : -1 250,00 pour un crédit, 0 si vous n\'en avez pas.')
4. $this->assertSame(0, CreditDeTva::query()->withoutGlobalScope(SocieteScope::class)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avant_la_fin_de_la_premiere_periode_le_bouton_est_grise_avec_sa_date`

- **Ligne** : 123
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `Livewire::test(TableauDeBord::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertActionDisabled('declarerLeCredit')
3. ->assertSee('Disponible le 01/12/2026.')
4. ->assertSee('En attente de la déclaration de votre crédit de TVA')
5. ->assertSee('PILIQI calcule déjà votre TVA depuis le 12/11/2026.')
6. ->assertSeeHtml('data-message-de-la-tva="attente"')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_bord_de_la_societe_montre_le_message_et_la_carte_de_la_tva_reportee`

- **Ligne** : 143
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TableauDeBord::class)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'societe'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSee('Indiquez le crédit de TVA de votre déclaration de novembre 2026, ou d\'une plus récente')
3. ->assertSeeHtml('data-message-de-la-tva="a_saisir"')
4. ->assertSeeHtml('#credit-de-tva')
5. ->assertSee('TVA à payer (estimation) · Décembre 2026')
6. ->assertSee('estimation : crédit de TVA non déclaré')
7. ->assertSee('TVA du mois 0,00 € − crédit reporté 0,00 € (non déclaré).')
8. ->assertSee('Indiquer ou voir le crédit de TVA')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_lit_le_credit_a_verifier_le_confirme_puis_le_corrige_depuis_la_page_du_client`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DeclarerUnCreditDeTvaAction::class)` ; `->handle($this->proprietaire, $this->societe, '2026-11', -125000)` ; `app(TableauDeBordDesClients::class)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])` ; `->callAction('confirmerLeCredit', [], ['credit' => (string) $credit->uuid])` ; `->callAction('corrigerLeCredit', ['solde' => '-1 200,00', 'motif' => 'Ligne 27 de la CA3 de novembre'], ['credit' => (string) $credit->uuid])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([true], array_column(app(TableauDeBordDesClients::class)->pour($collaborateur), 'credit_a_verifier'))
5. ->assertSee('Le crédit de TVA de la société')
6. ->assertSee('À vérifier')
7. ->assertActionHidden('modifierLeCredit', ['credit' => (string) $credit->uuid])
8. ->assertNotified('Crédit de TVA vérifié.')
9. ->assertSee('Vérifié par le comptable')
10. ->assertNotified('Crédit de TVA corrigé.')
11. ->assertSee('motif : Ligne 27 de la CA3 de novembre')
12. $this->assertSame([-120000, ValideePar::Cabinet], [$credit->fresh()->solde, $credit->fresh()->verifie_comme])
13. $this->assertSame([false], array_column(app(TableauDeBordDesClients::class)->pour($collaborateur), 'credit_a_verifier'))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_declare_lit_le_credit_de_depart_a_verifier_sur_sa_page`

- **Ligne** : 198
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DeclarerUnCreditDeTvaAction::class)` ; `->handle($this->proprietaire, $this->societe, '2026-11', -125000)` ; `Livewire::test(TableauDeBordDeLaSociete::class)` ; `app(ConfirmerUnCreditDeTvaAction::class)` ; `->handle($expert, $this->societe, (string) $credit->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeHtml('data-credit-de-tva-a-verifier')
3. ->assertSee('Crédit de TVA de départ à vérifier : -1 250,00 € (déclaration de novembre 2026)')
4. ->assertDontSeeHtml('data-credit-de-tva-a-verifier')
5. ->assertSee('Crédit de TVA vérifié le 15/12/2026')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seuls_le_proprietaire_et_le_comptable_changent_le_credit_et_le_magasin_n_a_ni_bloc_ni_report`

- **Ligne** : 226
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DeclarerUnCreditDeTvaAction::class)` ; `->handle($this->proprietaire, $this->societe, '2026-11', -125000)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::MAGASIN])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeHtml('data-credit-de-tva')
3. ->assertSee('-1 250,00 €')
4. ->assertActionHidden('declarerLeCredit')
5. ->assertActionHidden('modifierLeCredit', ['credit' => (string) $credit->uuid])
6. ->assertActionHidden('confirmerLeCredit', ['credit' => (string) $credit->uuid])
7. ->assertDontSeeHtml('data-credit-de-tva')
8. ->assertDontSee('-1 250,00 €')
9. ->assertDontSeeHtml('data-credit-de-tva')
10. ->assertDontSeeHtml('data-message-de-la-tva')
11. ->assertDontSeeHtml('data-report-du-credit="avec_credit_declare"')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_a_le_lien_du_credit_sous_le_graphique_de_la_tva`

- **Ligne** : 264
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'cabinet', 'lien' => (string) $lien->uuid])` ; `app(TenantContext::class)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'expert_comptable'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertSee('Indiquer ou voir le crédit de TVA')
5. ->assertSeeHtml(e(ClientDuCabinetResource::getUrl('charges', ['record' => (string) $lien->uuid], panel: 'cabinet', tenant: $cabinet).'#credit-de-tva'))
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. ->assertSee('Indiquer ou voir le crédit de TVA')
8. ->assertSeeHtml('#credit-de-tva')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_administrateur_qui_voit_la_carte_de_la_tva_lit_le_message_sans_montant`

- **Ligne** : 290
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DeclarerUnCreditDeTvaAction::class)` ; `->handle($this->proprietaire, $this->societe, '2026-11', -125000)` ; `Livewire::test(TableauDeBord::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSeeHtml('data-message-de-la-tva="non_verifie"')
3. ->assertSee('Crédit de TVA saisi, non vérifié par un comptable')
4. ->assertSee('Indiqué avec la déclaration de novembre 2026, il compte déjà dans votre TVA : le propriétaire le fait vérifier par votre expert-comptable.')
5. ->assertDontSee('1 250,00 €')
6. ->assertDontSeeHtml('data-geste-du-message')
7. ->assertDontSeeHtml('data-message-de-la-tva')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_lit_les_phrases_qui_lui_sont_adressees_avant_toute_declaration`

- **Ligne** : 317
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertSee('data-message-de-la-tva="attente"', false)
6. ->assertSee('En attente de la déclaration du crédit de TVA de la société')
7. ->assertSee('PILIQI calcule déjà sa TVA depuis son arrivée, le 12/11/2026.')
8. ->assertSee('Indiquer le crédit de TVA')
9. ->assertDontSee('Indiquer mon crédit de TVA')
10. ->assertDontSee('de vos déclarations')
11. ->assertOk()
12. ->assertSee('data-message-de-la-tva="a_saisir"', false)
13. ->assertSee('Crédit de TVA de la déclaration de novembre 2026, ou d\'une plus récente, à indiquer')
14. ->assertSee('Il se déclare pour n\'importe quel mois depuis son arrivée (novembre 2026).')
15. ->assertSee('Indiquer le crédit de TVA')
16. ->assertDontSee('Indiquer mon crédit de TVA')
17. ->assertDontSee('votre déclaration')
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_pages_d_un_client_du_cabinet_ne_lisent_le_credit_que_par_ses_colonnes_nommees`

- **Ligne** : 353
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `app(TenantContext::class)` ; `app(DeclarerUnCreditDeTvaAction::class)` ; `->handle($this->proprietaire, $this->societe, '2026-11', -125000)` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'cabinet', 'lien' => (string) $lien->uuid])` ; `Livewire::test(TableauDeBordDuCabinet::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertSeeHtml('data-credit-de-tva')
5. ->assertSee('Indiquer ou voir le crédit de TVA')
6. ->assertSee('Crédit de TVA de départ à vérifier')
7. ->assertOk()
8. ->assertSee('data-message-de-la-tva="a_verifier"', false)
9. $this->assertNotEmpty($lectures)
10. $this->assertTrue(str_starts_with($sql, $permises[0]) || str_starts_with($sql, $permises[1]), "Une lecture du crédit de TVA nomme ses colonnes : {$sql}")
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_conseil_du_bloc_ne_se_repete_pas_et_s_adresse_a_qui_le_lit`

- **Ligne** : 394
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::CABINET, 'lien' => (string) $lien->uuid])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(1, substr_count($societe, 'Faites vérifier ce montant par votre expert-comptable'))
3. $this->assertStringContainsString('Il figure à la ligne « Crédit de TVA à reporter » de votre déclaration. Une erreur fausse toute la TVA à payer qui suit.', html_entity_decode($societe, ENT_QUOTES))
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertStringContainsString('Vérifiez ce montant sur la déclaration de la société.', $duComptable)
7. $this->assertStringContainsString('Il figure à la ligne « Crédit de TVA à reporter » de sa déclaration.', $duComptable)
8. $this->assertStringNotContainsString('votre expert-comptable', $duComptable)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_franchise_ou_sans_regime_la_page_ne_montre_ni_tva_ni_bloc`

- **Ligne** : 417
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-12 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(PageDesCharges::class, ['ecran' => PageDesCharges::SOCIETE])` ; `Livewire::test(TableauDeBord::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertSee('Aucune TVA à afficher : votre société est en franchise en base.')
5. ->assertDontSeeHtml('data-credit-de-tva')
6. ->assertDontSeeHtml('data-message-de-la-tva')
7. ->assertDontSeeHtml('data-message-de-la-tva')
8. ->assertSee('Choisissez le régime de TVA pour voir la TVA du mois.')
9. ->assertDontSeeHtml('data-credit-de-tva')
10. ->assertSeeHtml('data-message-de-la-tva="regime_a_choisir"')
11. ->assertSee('Choisissez d\'abord le régime de TVA de la société')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
