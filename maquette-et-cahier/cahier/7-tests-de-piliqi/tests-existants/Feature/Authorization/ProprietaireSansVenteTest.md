# `tests/Feature/Authorization/ProprietaireSansVenteTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (15)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 120 ; sorts : adapter 15

## `test_le_proprietaire_n_a_aucune_autorisation_de_vente_dans_aucun_de_ses_magasins`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($enVerification, 'Pas encore vérifié')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertEqualsCanonicalizing(PermissionRegistry::duProprietaire(TypeDActivite::Commerce), $proprietaire->autorisationsDans($magasin), $magasin->nom)
3. $this->assertFalse($proprietaire->can($autorisation), "{$magasin->nom} : {$autorisation}")
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_n_ouvre_pas_la_caisse_et_n_a_pas_de_caisse_personnelle`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(Caisse::getUrl(tenant: $magasin))` ; `app(FermerSaCaisseAction::class)` ; `->handle($proprietaire, $proprietaire)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. $this->assertFalse(Caisse::canAccess())
4. $this->assertFalse($proprietaire->tientUneCaisseDans($magasin))
5. $this->assertFalse($proprietaire->can('fermer', ClotureCaissePersonnelle::class))
6. $this->assertThrows(fn () => app(FermerSaCaisseAction::class)->handle($proprietaire, $proprietaire), AuthorizationException::class, LecteurDesDroits::REFUS)
7. $this->assertSame(0, ClotureCaissePersonnelle::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ne_voit_aucun_bouton_de_vente_a_l_ecran`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(FactureResource::getUrl('index', tenant: $magasin))` ; `Livewire::test(ListFactures::class)` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `Livewire::test(ListPaiements::class)` ; `Livewire::test(ListClotureCaissePersonnelles::class)` ; `$this->get(Caisse::getUrl(tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertDontSee('href="'.Caisse::getUrl(tenant: $magasin).'"', false)
4. ->assertActionHidden('create')
5. ->assertTableActionHidden('emettre', $brouillon)
6. ->assertTableActionHidden('encaisser', $ticket)
7. ->assertActionHidden('encaisser')
8. ->assertActionHidden('create')
9. ->assertActionHidden('fermer_ma_caisse')
10. ->assertForbidden()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ne_vend_pas_par_livewire`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_proprietaire_coche_et_decoche_avec_son_mot_de_passe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `Livewire::test(CreatePaiement::class)` ; `Livewire::test(ListFactures::class)` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertForbidden()
4. $this->assertSame([StatutFacture::Brouillon, StatutFacture::Emise], [$brouillon->fresh()->statut, $ticket->fresh()->statut])
5. $this->assertSame(0, Paiement::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ne_vend_pas_par_l_action_appelee_directement`

- **Ligne** : 159
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($proprietaire, Client::factory()->create(), $this->lignes())` ; `app(EmettreFactureAction::class)` ; `->handle($proprietaire, $brouillon)` ; `app(EnregistrerPaiementAction::class)` ; `->handle($proprietaire, $ticket->client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '12.00', 'recu_le' => Calendrier::deParis()->…` ; `app(EncaisserEnPlusieursModesAction::class)` ; `->handle($proprietaire, $ticket, [new PartDeReglement(ModePaiement::Especes, 1200)], [], Calendrier::deParis()->aujourdhui())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($geste, AuthorizationException::class, LecteurDesDroits::REFUS)
3. $this->assertSame([2, StatutFacture::Brouillon, StatutFacture::Emise], [Facture::query()->count(), $brouillon->fresh()->statut, $ticket->fresh()->statut])
4. $this->assertSame([0, $ventesAvant], [Paiement::query()->count(), EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente->value)->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_fabriquee_au_nom_du_proprietaire_est_refusee`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : fabriques : `PanierCaisse (avecLeProduit)`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)` ; `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. ->assertOk()
4. ->assertForbidden()
5. $this->assertSame([0, 0], [Facture::query()->count(), Paiement::query()->count()])
6. ->assertOk()
7. $this->assertSame([[(int) $responsable->id, StatutFacture::Payee]], Facture::query()->get()->map(fn (Facture $vente): array => [(int) $vente->cree_par, $vente->statut])->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_garde_la_consultation_la_cloture_du_jour_la_fermeture_d_une_caisse_la_contre_passation_et_l_envoi`

- **Ligne** : 203
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_proprietaire_coche_et_decoche_avec_son_mot_de_passe`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(FactureResource::getUrl('view', ['record' => $ticket], tenant: $magasin))` ; `app(EnvoyerDocumentAction::class)` ; `->handle($proprietaire, $ticket, 'client@example.test', null)` ; `app(ContrePasserPaiementAction::class)` ; `->handle($proprietaire, Paiement::query()->sole(), 'Mauvais mode')` ; `app(FermerSaCaisseAction::class)` ; `->handle($proprietaire, $responsable)` ; `app(CloturerCaisseAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee($ticket->numero)
4. $this->assertSame([1, (int) $proprietaire->id], [EnvoiDocument::query()->count(), (int) $envoi->envoye_par])
5. $this->assertSame([(int) $proprietaire->id, '-12.00'], [(int) $contrePassation->cree_par, $contrePassation->montant])
6. $this->assertSame([(int) $responsable->id, ModeFermetureCaisse::Responsable, 1], [(int) $releve->vendeur_id, $releve->mode_fermeture, $releve->nombre_ventes])
7. $this->assertSame([1, 1], [ClotureCaisse::query()->count(), $cloture->nombre_ventes])
8. $this->assertSame([], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->all())
9. $this->assertSame(0, ClotureCaissePersonnelle::query()->where('vendeur_id', $proprietaire->id)->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_contre_passe_un_paiement_mais_n_enregistre_pas_le_bon_paiement`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_proprietaire_coche_et_decoche_avec_son_mot_de_passe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerPaiementAction::class)` ; `->handle($responsable, $ticket->client, ['mode_paiement' => ModePaiement::Cheque->value, 'montant' => '12.00', 'recu_le' => Calendrier::deParis()->au…` ; `app(ContrePasserPaiementAction::class)` ; `->handle($proprietaire, $erreur, 'Chèque refusé')` ; `Livewire::test(ListPaiements::class)` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `->handle($proprietaire, $ticket->client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '12.00', 'recu_le' => Calendrier::deParis()->…` ; `->handle($responsable, $ticket->client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '12.00', 'recu_le' => Calendrier::deParis()->a…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::Emise, $ticket->fresh()->statut)
3. ->assertActionHidden('create')
4. ->assertActionHidden('encaisser')
5. $this->assertThrows(fn () => app(EnregistrerPaiementAction::class)->handle($proprietaire, $ticket->client, ['mode_paiement' => ModePaiement::Especes->value, 'montant' => '12.00', 'recu_le' => Calendrier::deParis()->aujourdhui()], [['facture_id' => $ticket->id, 'montant' => '12.00']]), AuthorizationException::class, LecteurDesDroits::REFUS)
6. $this->assertSame(2, Paiement::query()->count())
7. $this->assertSame(StatutFacture::Payee, $ticket->fresh()->statut)
8. $this->assertSame([$responsable->id], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->modelKeys())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_n_utilise_pas_un_bon_d_avoir_sur_un_ticket_impaye`

- **Ligne** : 262
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $this->comptoir(), [['ligne_facture_id' => $vendu->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $this->comptoir(), $this->lignes(50)))` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $this->comptoir(), $this->lignes(50))` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `app(EncaisserEnPlusieursModesAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('encaisser')
3. $this->assertThrows(fn () => app(EncaisserEnPlusieursModesAction::class)->handle($proprietaire, $ticket, [new PartDeReglement(ModePaiement::CarteBancaire, 3000)], [$bon->numero], Calendrier::deParis()->aujourdhui()), AuthorizationException::class, LecteurDesDroits::REFUS)
4. $this->assertSame([2000, StatutFacture::Emise], [$bon->fresh()->creditEnCentimes(), $ticket->fresh()->statut])
5. $this->assertSame([0, StatutFacture::Payee], [$bon->fresh()->creditEnCentimes(), $ticket->fresh()->statut])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_fait_les_avoirs_et_les_devis`

- **Ligne** : 285
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($proprietaire, $ticket->client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Article rendu')` ; `app(EmettreDevisAction::class)` ; `->handle($proprietaire, app(CreerDevisAction::class)->handle($proprietaire, Client::factory()->create(), $this->lignes()))` ; `app(CreerDevisAction::class)` ; `->handle($proprietaire, Client::factory()->create(), $this->lignes())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([(int) $proprietaire->id, '12.00'], [(int) $avoir->cree_par, $avoir->total_ttc])
3. $this->assertSame((int) $proprietaire->id, (int) $avoir->enregistrementDeVente()->firstOrFail()->operateur_id)
4. $this->assertSame(StatutDevis::Envoye, $devis->statut)
5. $this->assertNotNull($devis->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_note_une_preuve_d_exoneration_et_un_bordereau_de_detaxe`

- **Ligne** : 305
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_proprietaire_coche_et_decoche_avec_son_mot_de_passe`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $acme, $this->lignes(), ['nature_operation' => NatureOperation::ExportHor…` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $acme, $this->lignes(), ['nature_operation' => NatureOperation::ExportHorsUe, 'livraison_adresse' => '1 Main Street', 'livrais…` ; `Livewire::test(ViewFacture::class, ['record' => $export->getRouteKey()])` ; `Livewire::test(ViewFacture::class, ['record' => $detaxe->getRouteKey()])` ; `app(AjouterPreuveOperationAction::class)` ; `->handle($proprietaire, $export, TypePreuve::Mrn, '26FR000000123456E1', Calendrier::deParis()->aujourdhui(), 'Bureau de douane de Lyon')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionVisible('ajouter_preuve')
3. ->assertActionVisible('noter_bordereau_detaxe')
4. $this->assertSame([(int) $proprietaire->id, (int) $proprietaire->id], [(int) $preuve->note_par, (int) $bordereau->note_par])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_coche_les_autorisations_de_vente_d_un_vendeur_et_d_un_administrateur`

- **Ligne** : 328
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_administrateur_ne_vend_que_si_on_lui_coche_la_vente`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->set('mountedActionsData.0.autorisations', [])` ; `->callMountedAction()` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $magasin->societe, ['name' => 'Alix'], null, [...PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), ...Per…` ; `app(FermerSaCaisseAction::class)` ; `->handle($compte, $compte)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertEqualsCanonicalizing([PermissionRegistry::FACTURE_VIEW, ...PermissionRegistry::deVente()], $vendeur->autorisationsDans($magasin))
4. $this->assertSame([], array_values(array_diff(PermissionRegistry::deVente(), $administrateur->autorisationsDans($magasin))))
5. $this->assertSame((int) $compte->id, (int) self::vendreAuComptant($compte, Client::factory()->create(), $this->lignes())->cree_par)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_vente_ou_un_encaissement_signe_au_nom_du_proprietaire`

- **Ligne** : 360
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('enregistrements_fiscaux')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('enregistrements_fiscaux')->insert($copie([...$refusee, 'operateur_id' => $proprietaire->id]))), QueryException::class, GardesDeLaVente::MESSAGE)
3. $this->assertSame(0, DB::table('enregistrements_fiscaux')->where('operateur_id', $proprietaire->id)->count())
4. $this->assertSame(3, DB::table('enregistrements_fiscaux')->where('operateur_id', $proprietaire->id)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_facture_ou_un_paiement_au_nom_du_proprietaire_mais_pas_sa_contre_passation_ni_son_avoir`

- **Ligne** : 400
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerAvoirAction::class)` ; `->handle($responsable, $ticket->client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Retour')` ; `DB::table('factures')` ; `DB::table('paiements')` ; `DB::table('avoirs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->insert([...$facture, 'cree_par' => $proprietaire->id])), QueryException::class, GardesDeLaVente::MESSAGE)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $brouillon->id)->update(['cree_par' => $proprietaire->id])), QueryException::class, GardesDeLaVente::MESSAGE)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('paiements')->insert([...$paiement, 'cree_par' => $proprietaire->id])), QueryException::class, GardesDeLaVente::MESSAGE)
5. $this->assertSame([2, 1, (int) $responsable->id], [Facture::query()->count(), Paiement::query()->count(), (int) $brouillon->fresh()->cree_par])
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('paiements')->insert([...$paiement, ...$pasLOppose, 'cree_par' => $proprietaire->id, 'contre_passe_paiement_id' => $original->id])), QueryException::class, GardesDeLaVente::MESSAGE)
7. $this->assertSame(1, Paiement::query()->count())
8. $this->assertSame([1, 1, 0], [Paiement::query()->where('cree_par', $proprietaire->id)->whereNotNull('contre_passe_paiement_id')->count(), Avoir::query()->where('cree_par', $proprietaire->id)->count(), Facture::query()->where('cree_par', $proprietaire->id)->count(),])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_autorisation_du_registre_est_classee_vente_ou_hors_vente`

- **Ligne** : 446
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A6 : le propriétaire vend là où il a coché « Je vends moi-même ici », le refus reste ailleurs (`comptes-et-equipe.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame([], array_values(array_intersect($deVente, $horsVente)))
2. $this->assertEqualsCanonicalizing(PermissionRegistry::toutes(), [...$deVente, ...$horsVente])
3. $this->assertCount(count(PermissionRegistry::toutes()), [...$deVente, ...$horsVente])
4. $this->assertEqualsCanonicalizing([PermissionRegistry::FACTURE_CREATE, PermissionRegistry::FACTURE_EMETTRE, PermissionRegistry::PAIEMENT_CREER, PermissionRegistry::STOCK_VENDRE_SANS_STOCK], $deVente)
5. $this->assertContains($autorisation, $horsVente)
6. $this->assertEqualsCanonicalizing(array_values(array_diff($horsVente, [PermissionRegistry::CHARGES_VALIDER])), PermissionRegistry::duProprietaire(TypeDActivite::Commerce))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
