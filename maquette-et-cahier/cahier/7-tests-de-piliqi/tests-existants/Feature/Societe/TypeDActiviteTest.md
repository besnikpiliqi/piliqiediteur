# `tests/Feature/Societe/TypeDActiviteTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (15), 13 (3)
- **Objet** : Type de la société choisi à l'inscription et code d'activité.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 156 ; sorts : adapter 12, garder 3, retirer 3

## `test_le_menu_propose_les_trois_types_dans_l_ordre_sans_valeur_par_defaut`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(InscriptionSociete::class)` ; `->fillForm(['type_activite' => TypeDActivite::Services->value])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $page->assertFormFieldExists('type_activite', fn (Select $champ): bool => $champ->getLabel() === 'Votre activité' && $champ->getPlaceholder() === 'Choisissez votre activité' && array_keys($champ->getOptions()) === [TypeDActivite::Commerce->value, TypeDActivite::Services->value, TypeDActivite::Cabinet->value] && $champ->getState() === null && $champ->isRequired())
2. ->assertSeeText(TypeDActivite::rappelDuChoixDefinitif())
3. $this->assertStringContainsString(e($type->getLabel()), $options[$rang])
4. $this->assertStringContainsString(e($type->exemples()), $options[$rang])
5. ->assertSeeText(TypeDActivite::Services->aide())
6. ->assertSeeText('Si la loi exige une assurance professionnelle pour votre activité (la garantie décennale des travaux du bâtiment, par exemple), renseignez-la dans l\'identité de votre société : '.config('app.name').' l\'imprime sur vos devis et vos factures. Ce choix ne permet pas de vendre des articles.')
7. ->assertDontSeeText(TypeDActivite::Commerce->aide())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_sans_type_ou_avec_un_type_inconnu_est_refusee`

- **Ligne** : 113
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander(['type_activite' => $type])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->assertHasFormErrors(['type_activite' => $regle])
2. $this->assertSame(0, DemandeInscription::query()->count())
3. Mail::assertNothingSent()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_type_choisi_entre_dans_la_demande_avec_le_code_d_activite_et_se_rappelle_dans_l_e_mail`

- **Ligne** : 129
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travel(61)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander(['type_activite' => TypeDActivite::Services->value])` ; `app(RepertoireSirene::class)` ; `$this->demander(['siren' => SocieteFactory::sirenFictif(), 'type_activite' => TypeDActivite::Commerce->value, 'email' => 'paul@autre.fr'])`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertHasNoFormErrors()
3. $this->assertSame([['type_activite' => TypeDActivite::Services->value, 'code_activite' => '47.11B', 'nomenclature_activite' => 'NAFRev2'], ['type_activite' => TypeDActivite::Commerce->value, 'code_activite' => null, 'nomenclature_activite' => null],], $donnees)
4. $mail->assertSeeInText('Type d\'activité choisi : Services, sans vente d\'articles. Vous pourrez encore le changer en confirmant votre inscription ; il sera ensuite définitif.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_rappelle_le_type_et_permet_de_le_changer_sans_nouvel_e_mail`

- **Ligne** : 153
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `$this->demander()` ; `$this->get($lien)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. ->assertOk()
2. ->assertSeeText('SIREN : '.self::SIREN.' · type d\'activité choisi : Commerce ou atelier')
3. ->assertSeeInOrder([TypeDActivite::Commerce->getLabel(), TypeDActivite::Services->getLabel(), TypeDActivite::Cabinet->getLabel()])
4. ->assertSee('value="'.TypeDActivite::Commerce->value.'" checked', false)
5. ->assertSeeText(ConfirmerInscriptionController::CASE_DU_CHOIX_DEFINITIF)
6. ->assertSeeText(TypeDActivite::rappelDuChoixDefinitif())
7. ->assertRedirect()
8. $this->assertSame(TypeDActivite::Services, Societe::query()->sole()->type_activite)
9. Mail::assertSentCount(1)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rappel_du_choix_definitif_prend_en_charge_la_franchise_en_base_et_garde_le_refus_des_activites_exonerees`

- **Ligne** : 185
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(InscriptionSociete::class)` ; `$this->demander()` ; `$this->get($this->lienEnvoye())` ; `$this->inviterUneEntreprise($this->ouvrirUnCabinet(), SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `$this->get(route('cabinets.invitation.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame($phrase, TypeDActivite::rappelDuChoixDefinitif())
2. ->assertSeeText($phrase)
3. ->assertDontSeeText($ancienne)
4. ->assertOk()
5. ->assertSeeText($phrase)
6. ->assertDontSeeText($ancienne)
7. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
8. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
9. ->assertOk()
10. ->assertSeeText($phrase)
11. ->assertDontSeeText($ancienne)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ouverture_du_lien_n_interroge_pas_le_repertoire_et_ne_consomme_rien`

- **Ligne** : 200
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `$this->demander()` ; `$this->get($this->lienEnvoye())` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. ->assertOk()
2. ->assertSeeText('Votre code d\'activité au répertoire Sirene est 47.11B')
3. ->assertDontSeeText('56.10A')
4. $this->assertNull(DemandeInscription::query()->sole()->consommee_le)
5. $this->assertSame([0, []], [Societe::query()->count(), app(ServiceEnvoiRecommande::class)->envois()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_confirmation_sans_la_case_du_choix_definitif_ne_cree_rien`

- **Ligne** : 222
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demander()` ; `$this->post($lien, ['type_activite' => TypeDActivite::Services->value])` ; `$this->post($lien, ['choix_definitif' => '1'])` ; `$this->post($lien, ['type_activite' => 'boulangerie', 'choix_definitif' => '1'])` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. ->assertOk()
2. ->assertSeeText(ConfirmerInscriptionController::MESSAGE_CHOIX_DEFINITIF_A_CONFIRMER)
3. ->assertSee('value="'.TypeDActivite::Services->value.'" checked', false)
4. ->assertOk()
5. ->assertSeeText(ConfirmerInscriptionController::MESSAGE_TYPE_A_CHOISIR)
6. ->assertOk()
7. ->assertSeeText(ConfirmerInscriptionController::MESSAGE_TYPE_A_CHOISIR)
8. $this->assertSame([0, 0, []], [Societe::query()->count(), User::query()->count(), app(ServiceEnvoiRecommande::class)->envois()])
9. $this->assertNull(DemandeInscription::query()->sole()->consommee_le)
10. $this->assertGuest()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_societe_nait_avec_le_type_confirme_et_societe_inscrite_retient_le_type_et_le_code`

- **Ligne** : 246
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `$this->demander()` ; `app(RepertoireSirene::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. ->assertRedirect()
2. $this->assertSame(TypeDActivite::Services, $societe->type_activite)
3. $this->assertArrayNotHasKey('code_activite', $societe->getAttributes())
4. $this->assertSame(['code_activite' => '62.01Z', 'nomenclature_activite' => 'NAFRev2', 'type_activite' => TypeDActivite::Services->value], array_intersect_key($inscrite->nouvelles_valeurs, array_flip(['type_activite', 'code_activite', 'nomenclature_activite'])),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_hors_69_20z_est_refuse_au_formulaire_et_a_la_confirmation_sans_courrier_et_le_siren_reste_libre`

- **Ligne** : 270
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travel(61)` ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `$this->demander(['type_activite' => TypeDActivite::Cabinet->value])` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. ->assertHasFormErrors(['type_activite' => fn (array $reglesEnEchec, array $messages): bool => $messages === [ControleSirene::MOTIF_ACTIVITE_NON_COMPTABLE]])
2. $this->assertSame(0, DemandeInscription::query()->count())
3. ->assertHasNoFormErrors()
4. ->assertOk()
5. ->assertSeeText(ControleSirene::MOTIF_ACTIVITE_NON_COMPTABLE)
6. $this->assertSame([0, []], [Societe::query()->count(), app(ServiceEnvoiRecommande::class)->envois()])
7. $this->assertNull(DemandeInscription::query()->sole()->consommee_le)
8. $this->assertFalse(Societe::sirenPris(self::SIREN))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_sans_code_ou_d_une_autre_nomenclature_n_est_pas_refuse`

- **Ligne** : 310
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->demander(['siren' => $siren, 'type_activite' => TypeDActivite::Cabinet->value])` ; `app(ServiceEnvoiRecommande::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertRedirect()
3. $this->assertSame([$siren, TypeDActivite::Cabinet, true], [Societe::query()->sole()->siren, Societe::query()->sole()->type_activite, Societe::query()->sole()->attendSonCode()])
4. $this->assertCount(1, app(ServiceEnvoiRecommande::class)->envois())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_n_a_jamais_de_magasin`

- **Ligne** : 328
- **Sort** : retirer
- **Module** : 13
- **Clé** : —
- **Données de départ** : fabriques : `Magasin` ; aides : `inscrireUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($proprietaire, $cabinet, ['nom' => 'Cabinet', 'nic' => '00010'])` ; `DB::table('magasins')`.
- **Raison du retrait** : le test vérifie qu'un cabinet d'expertise comptable n'a jamais de magasin : un cabinet a désormais ses propres établissements (`CLAUDE.md`, « Produit » (« qui a, comme toute société, au moins un établissement, où il facture ses honoraires ») ; `cabinets.md`).
- **Ce que les assertions deviennent** : un cabinet crée son établissement comme toute société (module 1, `Feature/Tenancy/CreerUnEtablissementTest`, variante du cabinet) ; la base n'a plus de garde qui refuse un établissement dans un cabinet.
- **Assertions** (7) :

~~~~~
1. $this->assertSame([false, false], [$proprietaire->can('creerUnMagasin', $cabinet), $proprietaire->can('gererLesMagasins', $cabinet),])
2. $this->assertThrows(fn () => app(CreerEtablissementAction::class)->handle($proprietaire, $cabinet, ['nom' => 'Cabinet', 'nic' => '00010']), LogicException::class, CreerEtablissementAction::MESSAGE_CABINET_SANS_MAGASIN,)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => Magasin::forceCreate(['societe_id' => $cabinet->id, 'nom' => 'Cabinet', 'code' => 'CABINET', 'siret' => $cabinet->siren.'00017', 'pays' => 'FR', 'territoire' => Territoire::Metropole,])), QueryException::class, 'un cabinet d\'expertise comptable n\'a aucun magasin')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins')->where('id', $ailleurs->id)->update(['societe_id' => $cabinet->id])), QueryException::class, 'un cabinet d\'expertise comptable n\'a aucun magasin')
5. $this->assertSame(0, Magasin::query()->where('societe_id', $cabinet->id)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_ne_configure_que_son_identite_et_ses_collaborateurs_ni_equipe_de_magasin_ni_reglages_fiscaux`

- **Ligne** : 370
- **Sort** : retirer
- **Module** : 13
- **Clé** : —
- **Données de départ** : aides : `inscrireUneSociete()`, `inscrireUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `app(TenantContext::class)` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $cabinet, ['name' => 'Camille Durand'], null, [], AutorisationsSociete::toutes())` ; `app(ModifierParametresFiscauxSocieteAction::class)` ; `->handle($proprietaire, $cabinet, ['regime_tva' => RegimeTva::FranchiseEnBase->value, 'mois_fin_exercice' => 6])` ; `$this->get(IdentiteDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))` ; `$this->get(ParametresFiscauxSociete::getUrl(panel: 'societe', tenant: $cabinet))` ; `$this->get(MembreResource::getUrl('index', panel: 'societe', tenant: $cabinet))`.
- **Raison du retrait** : le test vérifie qu'un cabinet d'expertise comptable n'a jamais de magasin : un cabinet a désormais ses propres établissements (`CLAUDE.md`, « Produit » (« qui a, comme toute société, au moins un établissement, où il facture ses honoraires ») ; `cabinets.md`).
- **Ce que les assertions deviennent** : un cabinet crée son établissement comme toute société (module 1, `Feature/Tenancy/CreerUnEtablissementTest`, variante du cabinet) ; la base n'a plus de garde qui refuse un établissement dans un cabinet.
- **Assertions** (11) :

~~~~~
1. $this->assertSame([true, true, true, true, false], [$proprietaireDuCommerce->can('create', User::class), $proprietaireDuCommerce->can('creerUnAdministrateur', User::class), $proprietaireDuCommerce->can('voirLesParametresFiscaux', $commerce), $proprietaireDuCommerce->can('modifierLesParametresFiscaux', $commerce), $proprietaireDuCommerce->can('creerUnCollaborateur', User::class),])
2. $this->assertSame([false, false, false, false, true, true, true], [$proprietaire->can('create', User::class), $proprietaire->can('creerUnAdministrateur', User::class), $proprietaire->can('voirLesParametresFiscaux', $cabinet), $proprietaire->can('modifierLesParametresFiscaux', $cabinet), $proprietaire->can('voirLesParametres', $cabinet), $proprietaire->can('modifierLesParametres', $cabinet), $proprietaire->can('creerUnCollaborateur', User::class),])
3. $this->assertThrows(fn () => app(CreerAdministrateurAction::class)->handle($proprietaire, $cabinet, ['name' => 'Camille Durand'], null, [], AutorisationsSociete::toutes()), LogicException::class, CreerAdministrateurAction::MESSAGE_CABINET,)
4. $this->assertThrows(fn () => app(ModifierParametresFiscauxSocieteAction::class)->handle($proprietaire, $cabinet, ['regime_tva' => RegimeTva::FranchiseEnBase->value, 'mois_fin_exercice' => 6]), LogicException::class, ModifierParametresFiscauxSocieteAction::MESSAGE_CABINET,)
5. $this->assertSame([$proprietaire->id], User::query()->where('societe_id', $cabinet->id)->pluck('id')->all())
6. $this->assertSame($avant, $cabinet->fresh()->only(ModifierParametresFiscauxSocieteAction::CHAMPS))
7. ->assertOk()
8. ->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))
9. ->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_textes_de_la_verification_ne_parlent_a_un_cabinet_ni_de_magasins_ni_de_demonstration`

- **Ligne** : 422
- **Sort** : retirer
- **Module** : 13
- **Clé** : —
- **Données de départ** : aides : `inscrireUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `$this->saisirLeCodeDuCourrier($valide)`.
- **Raison du retrait** : le test vérifie qu'un cabinet d'expertise comptable n'a jamais de magasin : un cabinet a désormais ses propres établissements (`CLAUDE.md`, « Produit » (« qui a, comme toute société, au moins un établissement, où il facture ses honoraires ») ; `cabinets.md`).
- **Ce que les assertions deviennent** : un cabinet crée son établissement comme toute société (module 1, `Feature/Tenancy/CreerUnEtablissementTest`, variante du cabinet) ; la base n'a plus de garde qui refuse un établissement dans un cabinet.
- **Assertions** (12) :

~~~~~
1. $this->assertStringContainsString('Cabinet en attente du code de son courrier recommandé.', $bandeau)
2. $this->assertStringNotContainsStringIgnoringCase('magasin', $texte) ⟵ TypeDActiviteTest::assertTextesSansMagasinNiDemonstration()
3. $this->assertStringNotContainsStringIgnoringCase('démonstration', $texte) ⟵ TypeDActiviteTest::assertTextesSansMagasinNiDemonstration()
4. $this->assertTextesSansMagasinNiDemonstration([$bandeau])
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertContains('Votre cabinet est validé.', $avis)
7. $this->assertStringNotContainsStringIgnoringCase('magasin', $texte) ⟵ TypeDActiviteTest::assertTextesSansMagasinNiDemonstration()
8. $this->assertStringNotContainsStringIgnoringCase('démonstration', $texte) ⟵ TypeDActiviteTest::assertTextesSansMagasinNiDemonstration()
9. $this->assertTextesSansMagasinNiDemonstration([...$avis, $mail->render()])
10. $mail->assertSeeInText('Son espace reste consultable, en lecture seule.')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_avertissements_du_code_d_activite_ne_bloquent_jamais`

- **Ligne** : 474
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->demander(['type_activite' => $type->value])` ; `$this->get($lien)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertOk()
3. ->assertSeeText($avertissement)
4. ->assertRedirect()
5. $this->assertSame([$type, true], [Societe::query()->sole()->type_activite, Societe::query()->sole()->attendSonCode()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_avertissement_pour_un_code_absent_ou_d_une_autre_nomenclature`

- **Ligne** : 491
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->demander()` ; `$this->get($this->lienEnvoye())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([[], [], [], []], [AvertissementsDuCodeDActivite::pour(null, 'NAFRev2'), AvertissementsDuCodeDActivite::pour('47.91B', null), AvertissementsDuCodeDActivite::pour('47.91B', 'NAFRev1'), AvertissementsDuCodeDActivite::pour('4791B', 'NAFRev2'),])
2. ->assertHasNoFormErrors()
3. ->assertOk()
4. ->assertDontSeeText('D\'après le code d\'activité de votre entreprise')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_courrier_recommande_rappelle_le_type_choisi`

- **Ligne** : 512
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `app(TenantContext::class)` ; `app(EnvoyerCodeDeConfirmationAction::class)`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertStringContainsString('Type d\'activité choisi à l\'inscription : Services, sans vente d\'articles. Il ne pourra plus changer. S\'il ne convient pas, ne saisissez pas ce code et contactez l\'éditeur : l\'inscription sera close et votre entreprise pourra s\'inscrire de nouveau avec le bon type.', $verification)
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertStringNotContainsString('Type d\'activité', $this->texteDuPdf($envois->envois()[$courrier->reference_envoi]['pdf']))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_et_l_identite_rappellent_le_type_sans_permettre_de_le_changer`

- **Ligne** : 546
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : DataProvider ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`.
- **Geste** : `$this->get(VerificationSociete::getUrl(panel: 'societe', tenant: $societe))` ; `$this->get(IdentiteSociete::getUrl(panel: 'societe', tenant: $societe))` ; `Livewire::test(IdentiteSociete::class)` ; `->fillForm(['capital_social' => '1000', 'immatriculation' => 'RCS Paris'])` ; `->set('data.type_activite', $autre->value)` ; `->call('save')` ; `$this->saisirLeCodeDuCourrier($societe)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame("Votre société est inscrite comme « {$type->getLabel()} ». Si ce type est faux, ne saisissez pas le code : contactez l'éditeur, qui clôt l'inscription et libère votre SIREN.", $rappel)
2. ->assertOk()
3. ->assertSeeText($rappel)
4. ->assertOk()
5. ->assertSeeText(['Type d\'activité', $type->getLabel()])
6. ->assertFormFieldDoesNotExist('type_activite')
7. ->assertHasNoFormErrors()
8. $this->assertSame($type, $societe->fresh()->type_activite)
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. ->assertOk()
11. ->assertDontSeeText('Votre société est inscrite comme')
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_une_cloture_pour_type_errone_la_meme_personne_se_reinscrit_avec_le_meme_siren_la_meme_adresse_et_un_autre_type`

- **Ligne** : 578
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `SIREN`, `ADRESSE`.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `$this->demander(['type_activite' => TypeDActivite::Services->value])`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertRedirect()
3. $this->assertSame([self::SIREN, TypeDActivite::Services, true, self::ADRESSE], [$nouvelle->siren, $nouvelle->type_activite, $nouvelle->attendSonCode(), $nouveauCompte->email],)
4. $this->assertSame([true, MotifCloture::TypeErrone, TypeDActivite::Commerce], [$close->fresh()->estClose(), $close->fresh()->motif_cloture, $close->fresh()->type_activite])
5. $this->assertSame([null, (int) $close->id], [$ancienCompte->email, (int) $ancienCompte->societe_id])
6. $this->assertNotSame($ancienCompte->id, $nouveauCompte->id)
7. $this->assertNotSame($ancienCompte->identifiantDeConnexion(), $nouveauCompte->identifiantDeConnexion())
8. $this->assertStringContainsString('Votre entreprise peut s\'inscrire de nouveau avec le bon type d\'activité, avec la même adresse e-mail et le même SIREN', $ancienCompte->notifications()->sole()->data['body'])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
