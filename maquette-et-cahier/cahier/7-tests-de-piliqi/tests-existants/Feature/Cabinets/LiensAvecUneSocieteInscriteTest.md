# `tests/Feature/Cabinets/LiensAvecUneSocieteInscriteTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (23)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 23 ; **assertions** (développées dans les aides) : 258 ; sorts : adapter 19, garder 4

## `test_le_proprietaire_d_une_societe_trouve_un_cabinet_verifie_par_siren_ou_par_nom_sans_casse_ni_accents`

- **Ligne** : 61
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([$cabinet->id], $recherche->pour((string) $cabinet->siren)->modelKeys())
4. $this->assertSame([$cabinet->id], $recherche->pour('etienne compta')->modelKeys())
5. $this->assertSame([$cabinet->id], $recherche->pour('ÉTIENNE')->modelKeys())
6. $this->assertSame([], $recherche->pour('et')->modelKeys())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_ne_montre_ni_un_cabinet_non_verifie_ni_une_societe_qui_n_est_pas_un_cabinet_et_se_limite_a_vingt`

- **Ligne** : 74
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RechercheDesCabinets::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertSame([$verifie->id], $trouves->modelKeys())
7. $this->assertNotContains($boutique->id, $trouves->modelKeys())
8. $this->assertStringContainsString('select "id", "uuid", "siren", "raison_sociale", "siege_code_postal", "siege_ville" from "societes"', $colonnes[0])
9. $this->assertSame(20, RechercheDesCabinets::RESULTATS_AU_PLUS)
10. $this->assertStringContainsString('limit 20', $colonnes[0])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_designer_un_cabinet_envoie_la_demande_et_le_lien_nait_quand_le_cabinet_accepte`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $demande)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame([EtatDuLien::DemandeParLeClient, OrigineDuLien::DesignationDuClient, null], [$demande->etat, $demande->origine, DB::table('liens_cabinet')->value('jeton_hache')])
5. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::LienDemande))
6. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::LienDemande))
7. $this->assertContains('Demande de lien d\'un client', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
8. $this->assertSame(EtatDuLien::Actif, $lien->fresh()->etat)
9. $this->assertSame(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), $lien->autorisations())
10. $this->assertTrue($this->proprietaireDuCabinet($cabinet)->peutOuvrir($magasin))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lien_de_la_demande_mene_apres_la_connexion_du_proprietaire_a_la_page_de_rattachement`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))` ; `$this->actingAs($autre)`.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@cliente.test')` ; `$this->get($url)` ; `$this->get(route('cabinets.rattachement.afficher', ['jeton' => str_repeat('x', 64)]))` ; `app(RetirerLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $demande)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertOk()
5. ->assertSeeText([(string) $cabinet->raison_sociale, (string) $magasin->societe->siren])
6. ->assertDontSeeText('BOULANGERIE SECRETE')
7. $this->assertSame($url, session('url.intended'))
8. ->assertRedirect(RattachementDUnCabinet::getUrl(['lien' => $demande->uuid], panel: 'societe', tenant: $magasin->societe))
9. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
10. ->assertForbidden()
11. ->assertSeeText(RattachementAuCabinetController::MESSAGE_AUTRE_COMPTE)
12. ->assertDontSeeText('BOULANGERIE SECRETE')
13. ->assertStatus(410)
14. ->assertSeeText(RattachementAuCabinetController::MESSAGE_LIEN_INVALIDE)
15. ->assertStatus(410)
16. ->assertSeeText(RattachementAuCabinetController::MESSAGE_LIEN_INVALIDE)
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_rattachement_accepte_avec_les_autorisations_par_defaut_ou_ajustees_ou_refuse`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@cliente.test')` ; `Livewire::test(RattachementDUnCabinet::class, ['lien' => $demande->uuid])` ; `->mountAction('accepterEnAjustant')` ; `->set('mountedActionsData.0.consultations', [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES])` ; `->set('mountedActionsData.0.achats', [PermissionRegistry::FACTURE_ACHAT_CREER])` ; `->callMountedAction()` ; `$this->demanderLeRattachement($cabinet, $autre->societe, 'compta@autre.test')` ; `Livewire::test(RattachementDUnCabinet::class, ['lien' => $refusee->uuid])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertActionVisible('accepterParDefaut')
5. ->assertActionVisible('accepterEnAjustant')
6. ->assertActionVisible('refuser')
7. ->assertRedirect(CabinetComptable::getUrl(panel: 'societe', tenant: $magasin->societe))
8. $this->assertSame([EtatDuLien::Actif, null], [$lien->etat, DB::table('liens_cabinet')->where('id', $lien->id)->value('jeton_hache')])
9. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES, PermissionRegistry::FACTURE_ACHAT_CREER], $lien->autorisations())
10. $this->assertCount(1, collect($this->modificationsDesDroits($magasin))->where('membre.id', $this->proprietaireDuCabinet($cabinet)->id))
11. $this->assertSame('ajustees', $entree->nouvelles_valeurs['autorisations'])
12. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
13. $this->assertSame([EtatDuLien::Refuse, null], [$refusee->fresh()->etat, DB::table('liens_cabinet')->where('id', $refusee->id)->value('jeton_hache')])
14. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
15. $this->assertSame(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), $parDefaut->fresh()->autorisations())
16. $this->assertSame('par_defaut', collect($this->entreesDAudit($troisieme->societe, ActionAuditee::LienActive))->sole()->nouvelles_valeurs['autorisations'])
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_rattachement_ne_propose_les_achats_et_le_stock_qu_a_un_client_qui_a_des_articles`

- **Ligne** : 179
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@services.test')` ; `Livewire::test(RattachementDUnCabinet::class, ['lien' => $demande->uuid])` ; `->mountAction('accepterEnAjustant')` ; `app(TenantContext::class)` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDe($magasin), $demande, [PermissionRegistry::FACTURE_ACHAT_CREER])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertFormFieldIsHidden('achats', 'mountedActionForm')
5. ->assertFormFieldIsVisible('consultations', 'mountedActionForm')
6. $this->assertThrows(fn () => app(AccepterLaDemandeDeLienAction::class)->handle($this->proprietaireDe($magasin), $demande, [PermissionRegistry::FACTURE_ACHAT_CREER]), InvalidArgumentException::class)
7. $this->assertSame(EtatDuLien::DemandeParLeCabinet, $demande->fresh()->etat)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_rattachement_d_une_autre_societe_ou_d_une_demande_close_est_neutre`

- **Ligne** : 197
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $autre->societe, 'compta@autre.test')` ; `$this->lierLeCabinet($cabinet, $magasin)` ; `Livewire::test(RattachementDUnCabinet::class, ['lien' => $uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertSeeText(AccepterLaDemandeDeLienAction::MESSAGE_PLUS_VALABLE)
6. ->assertActionHidden('accepterParDefaut')
7. ->assertActionHidden('refuser')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_designer_le_cabinet_qui_a_deja_demande_le_lien_l_accepte`

- **Ligne** : 215
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@cliente.test')` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame(EtatDuLien::Actif, $lien->fresh()->etat)
5. $this->assertSame(1, DB::table('liens_cabinet')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_se_refuse_ou_se_retire_et_s_inscrit_aux_deux_journaux`

- **Ligne** : 227
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)` ; `app(RefuserLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $designation)` ; `->handle($this->proprietaireDe($autre), $autre->societe, $cabinet)` ; `app(RetirerLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDe($autre), $retiree)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame(EtatDuLien::Refuse, $designation->fresh()->etat)
5. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::LienRefuse))
6. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::LienRefuse))
7. $this->assertContains('Demande de lien refusée', $this->proprietaireDe($magasin)->notifications()->get()->pluck('data.title')->all())
8. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
9. $this->assertSame(EtatDuLien::Retire, $retiree->fresh()->etat)
10. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienRetiree))
11. $this->assertCount(1, $this->entreesDAudit($autre->societe, ActionAuditee::DemandeDeLienRetiree))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reponse_du_cabinet_a_une_demande_ne_laisse_sa_trace_qu_au_journal_du_cabinet`

- **Ligne** : 257
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDuCabinet($cabinet))`.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($refuse), $refuse->societe, $cabinet)` ; `->handle($this->proprietaireDe($accepte), $accepte->societe, $cabinet)` ; `$this->get(InvitationsEtDemandes::getUrl(panel: 'cabinet', tenant: $cabinet))` ; `app(ComponentRegistry::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertOk()
6. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
7. ->assertOk()
8. ->assertOk()
9. $this->assertSame([EtatDuLien::Refuse, EtatDuLien::Actif], [$aRefuser->fresh()->etat, $aAccepter->fresh()->etat])
10. $this->assertSame(['203.0.113.88', '203.0.113.88'], $traces([...$this->entreesDAudit($cabinet, ActionAuditee::LienRefuse), ...$this->entreesDAudit($cabinet, ActionAuditee::LienActive)]))
11. $this->assertSame([], $traces([...$this->entreesDAudit($refuse->societe, ActionAuditee::LienRefuse), ...$this->entreesDAudit($accepte->societe, ActionAuditee::LienActive)]))
12. $this->assertNotSame([], $nouveaux)
13. $this->assertFalse(app(TenantContext::class)->runAs($accepte, fn (): bool => DB::table('traces_evenements')->whereIn('enregistrement_fiscal_id', $nouveaux)->exists()))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_designer_de_nouveau_apres_l_echeance_expire_la_demande_perimee_sans_attendre_la_tache_horaire`

- **Ligne** : 292
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:30:00'))` ; `$this->travelTo(self::aParis('2026-10-26 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(DesignerUnCabinetAction::class)->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet), LogicException::class, DesignerUnCabinetAction::MESSAGE_DEJA_DEMANDE)
5. $this->assertSame(EtatDuLien::DemandeParLeClient, $designation->fresh()->etat)
6. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->count())
7. $this->assertCount(0, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienExpiree))
8. $this->assertTrue($nouvelle->isNot($designation))
9. $this->assertTrue($nouvelle->estUneDemandeValable())
10. $this->assertSame(EtatDuLien::Expire, $designation->fresh()->etat)
11. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienExpiree))
12. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::DemandeDeLienExpiree))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_expire_apres_sept_jours`

- **Ligne** : 317
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@cliente.test')` ; `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($autre), $autre->societe, $cabinet)` ; `$this->artisan('app:expirer-invitations-cabinets')` ; `$this->get(route('cabinets.rattachement.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->assertSuccessful()
6. $this->assertSame([EtatDuLien::Expire, EtatDuLien::Expire], [LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->sole()->etat, $designation->fresh()->etat])
7. $this->assertSame(0, DB::table('liens_cabinet')->whereNotNull('jeton_hache')->count())
8. $this->assertCount(2, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienExpiree))
9. ->assertStatus(410)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_n_a_qu_un_cabinet_lie_et_en_lier_un_autre_met_fin_au_precedent`

- **Ligne** : 336
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($ancien, $magasin)` ; `(new AvisDuCabinet($ancien, 'Avis sur ce client', 'Un avis.', clientId: $magasin->societe_id))` ; `$this->lierLeCabinet($nouveau, $magasin)` ; `$this->declarerSonExpertComptable($magasin, siren: '000000927', remplacer: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (22) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::Remplace, EtatDuLien::Actif], [$premier->fresh()->etat, $premier->fresh()->motif_fin, $second->etat])
7. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->where('etat', 'actif')->count())
8. $this->assertSame(0, DB::table('clients_confies')->count())
9. $this->assertSame([$this->proprietaireDuCabinet($ancien)->id, $collaborateur->id], $fin)
10. $this->assertSame('remplace', $termineAuCabinet->nouvelles_valeurs['motif'])
11. $this->assertStringNotContainsString((string) $nouveau->raison_sociale, json_encode($termineAuCabinet->getAttributes(), JSON_THROW_ON_ERROR))
12. $this->assertSame([], array_diff(array_keys($termineAuCabinet->nouvelles_valeurs['droits']), [$this->proprietaireDuCabinet($ancien)->id, $collaborateur->id]))
13. $this->assertStringNotContainsString((string) $ancien->raison_sociale, json_encode($activeAuNouveau->getAttributes(), JSON_THROW_ON_ERROR))
14. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::LienTermine))
15. $this->assertNotContains('Avis sur ce client', $collaborateur->notifications()->get()->pluck('data.title')->all())
16. $this->assertContains('Lien terminé', $collaborateur->notifications()->get()->pluck('data.title')->all())
17. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::Remplace], [$second->fresh()->etat, $second->fresh()->motif_fin])
18. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::Remplace, EtatDuLien::Actif], [$declaration->fresh()->etat, $declaration->fresh()->motif_fin, $troisieme->etat])
19. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
20. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->whereIn('etat', ['actif', 'declare'])->count())
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_du_cabinet_accepte_la_demande_d_un_client_controle_dans_son_cabinet`

- **Ligne** : 373
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `collaborateur()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($collaborateur, $demande)` ; `app(RefuserLaDemandeDeLienAction::class)` ; `->set($magasin)` ; `->handle($this->proprietaireDuCabinet($cabinet), $demande)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows($geste, AuthorizationException::class)
5. $this->assertSame(EtatDuLien::DemandeParLeClient, $demande->fresh()->etat)
6. $this->assertSame(EtatDuLien::Actif, $demande->fresh()->etat)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_rattachement_ne_valide_jamais_une_societe_qui_attend_son_code`

- **Ligne** : 391
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DesignerUnCabinetAction::class)` ; `->handle($proprietaire, $enAttente, $cabinet)` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $demande)` ; `$this->demanderLeRattachement($cabinet, $autre, 'compta@autre.test')` ; `Livewire::test(RattachementDUnCabinet::class, ['lien' => $demandeDuCabinet->uuid])` ; `->callAction('accepterParDefaut')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertTrue($enAttente->fresh()->attendSonCode())
4. $this->assertCount(0, $this->entreesDAudit($enAttente, ActionAuditee::SocieteValidee))
5. ->assertSeeText('Accepter ce rattachement ne valide pas votre société : saisissez le code du courrier envoyé à votre siège.')
6. $this->assertTrue($autre->fresh()->attendSonCode())
7. $this->assertSame(EtatDuLien::Actif, $demandeDuCabinet->fresh()->etat)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_du_client_designe_accepte_regle_et_met_fin_au_lien`

- **Ligne** : 414
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `administrateur()`, `responsable()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($compte, $magasin->societe, $cabinet)` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($compte, $lien, [])` ; `app(MettreFinAuLienAction::class)` ; `->handle($compte, $lien)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(DesignerUnCabinetAction::class)->handle($compte, $magasin->societe, $cabinet), AuthorizationException::class)
5. $this->assertThrows(fn () => app(ReglerLesAutorisationsDuCabinetAction::class)->handle($compte, $lien, []), AuthorizationException::class)
6. $this->assertThrows(fn () => app(MettreFinAuLienAction::class)->handle($compte, $lien), AuthorizationException::class)
7. ->assertForbidden()
8. $this->assertSame(EtatDuLien::Actif, $lien->fresh()->etat)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_du_cabinet_accepte_ou_met_fin_au_lien_du_cote_du_cabinet`

- **Ligne** : 434
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(MettreFinAuLienAction::class)` ; `->handle($collaborateur, $lien)` ; `->handle($this->proprietaireDuCabinet($cabinet), $lien)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(MettreFinAuLienAction::class)->handle($collaborateur, $lien), AuthorizationException::class)
5. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::ParLeCabinet], [$lien->fresh()->etat, $lien->fresh()->motif_fin])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_du_cote_du_cabinet_un_collaborateur_ne_voit_que_les_liens_de_ses_clients_confies_et_aucune_demande`

- **Ligne** : 453
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDe()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $client)` ; `$this->lierLeCabinet($cabinet, $this->ouvrirUneSociete(['nom' => 'Autre boutique cliente']))` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($demandeur), $demandeur->societe, $cabinet)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertSame([true, true, true], $voit($proprietaire))
7. $this->assertSame([true, false, false], $voit($collaborateur))
8. $this->assertFalse($compte->can($geste, $lien), $geste)
9. $this->assertTrue($compte->can('mettreFin', $lien))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_invite_son_cabinet_a_creer_son_espace_sans_garder_son_adresse`

- **Ligne** : 482
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(InviterSonCabinetACreerSonEspaceAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, 'expert@cabinet.test')` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, "expert{$numero}@cabinet.test")` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, 'expert6@cabinet.test')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($mail->hasTo('expert@cabinet.test'))
3. $this->assertStringContainsString('type=cabinet', html_entity_decode($mail->render()))
4. $this->assertSame(['envoye' => true], $entree->nouvelles_valeurs)
5. $this->assertStringNotContainsString('cabinet.test', json_encode(DB::table('journal_audit')->get()->all(), JSON_THROW_ON_ERROR))
6. $this->assertThrows(fn () => app(InviterSonCabinetACreerSonEspaceAction::class)->handle($this->proprietaireDe($magasin), $magasin->societe, 'expert6@cabinet.test'), LogicException::class)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_prend_fin_quand_une_autre_personne_saisit_le_code_du_courrier`

- **Ligne** : 503
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $societe)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($societe->proprietaire()->sole(), $societe->fresh(), $autreCabinet)` ; `$this->saisirLeCodeCommeUneAutrePersonne($societe, 'reprise@societe.test')` ; `app(TenantContext::class)` ; `->handle($nouveau, $societe->fresh(), $cabinet)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
6. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::ProprietaireRemplace], [$lien->fresh()->etat, $lien->fresh()->motif_fin])
7. $this->assertSame(EtatDuLien::Retire, $demande->fresh()->etat)
8. $this->assertContains('Lien terminé', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
9. $this->assertContains('Demande de lien retirée', $this->proprietaireDuCabinet($autreCabinet)->notifications()->get()->pluck('data.title')->all())
10. $this->assertSame(EtatDuLien::DemandeParLeClient, $nouvelle->etat)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_prend_fin_quand_l_inscription_est_close_sans_validation`

- **Ligne** : 533
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()`, `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->lierLeCabinet($cabinet, $societe)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($societe->proprietaire()->sole(), $societe->fresh(), $autreCabinet)` ; `app(TenantContext::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')` ; `app(CloreLInscriptionAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. ->assertSuccessful()
6. $this->assertTrue($societe->fresh()->estClose())
7. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::InscriptionClose, EtatDuLien::Retire], [$lien->fresh()->etat, $lien->fresh()->motif_fin, $demande->fresh()->etat])
8. $this->assertContains($this->proprietaireDuCabinet($cabinet)->id, collect($this->modificationsDesDroits($magasin))->where('apres', null)->pluck('membre.id')->all())
9. $this->assertContains('Lien terminé', $this->proprietaireDuCabinet($cabinet)->notifications()->get()->pluck('data.title')->all())
10. $this->assertFalse($societe->proprietaire()->sole()->can('gererSonCabinet', $societe->fresh()))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_d_une_inscription_previent_le_cabinet_de_la_fin_de_sa_demande_sans_le_motif`

- **Ligne** : 566
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $societe, 'compta@inscription.test')` ; `app(CloreLInscriptionAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([EtatDuLien::Retire], LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $societe->id)->pluck('etat')->all())
4. $this->assertSame("La demande de lien avec le SIREN {$societe->siren} a pris fin.", $avis->data['body'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_demande_de_lien_rattachee_au_cabinet`

- **Ligne** : 579
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert(['uuid' => (string) Str::uuid(), 'societe_id' => $cabinet->id, 'cabinet_id' => $cabinet->id, 'origine' => 'designation_du_client', 'etat' => 'demande_par_le_client', 'demande_le' => now(), 'expire_le' => now(), 'created_at' => now(), 'updated_at' => now(),])), QueryException::class)
5. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
