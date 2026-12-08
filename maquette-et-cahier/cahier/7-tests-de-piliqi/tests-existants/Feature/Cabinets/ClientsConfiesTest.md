# `tests/Feature/Cabinets/ClientsConfiesTest.php`

- **Sort du fichier** : adapter
- **Module** : 14 (6)
- **Objet** : Ce que le lien ouvre au cabinet chez son client.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 61 ; sorts : adapter 6

## `test_le_proprietaire_du_cabinet_confie_et_retire_un_client_et_l_acces_suit_aussitot`

- **Ligne** : 35
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `Livewire::test(FicheDuCollaborateur::class, ['record' => $collaborateur->getRouteKey()])` ; `->callAction('confierDesClients', ['liens' => [(string) $lien->id]])` ; `Livewire::test(ListClientsDuCabinet::class)` ; `->callTableAction('confier', $lien, ['collaborateurs' => []])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($collaborateur->peutOuvrir($magasin))
5. $this->assertTrue($collaborateur->fresh()->peutOuvrir($magasin))
6. $this->assertContains('Client confié : '.$magasin->societe->getFilamentName(), $collaborateur->notifications()->get()->pluck('data.title')->all())
7. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::ClientsConfiesModifies))
8. $this->assertFalse($collaborateur->fresh()->peutOuvrir($magasin))
9. $this->assertSame(0, DB::table('clients_confies')->count())
10. $this->assertNotContains('Client confié : '.$magasin->societe->getFilamentName(), $collaborateur->notifications()->get()->pluck('data.title')->all())
11. $this->assertContains('Client retiré', $collaborateur->notifications()->get()->pluck('data.title')->all())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_clients_confie_un_client_aux_seuls_collaborateurs_coches`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `Livewire::test(ListClientsDuCabinet::class)` ; `->callTableAction('confier', $lien, ['collaborateurs' => [(string) $coche->id]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertNotified('Les collaborateurs de ce client sont enregistrés.')
5. $this->assertSame([true, false], [$coche->fresh()->peutOuvrir($magasin), $autre->fresh()->peutOuvrir($magasin)])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_on_ne_confie_qu_un_client_lie_a_son_cabinet`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(MettreFinAuLienAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $termine)` ; `$this->lierLeCabinet($autreCabinet, $autre)` ; `app(ConfierDesClientsAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $collaborateur, [$lien->id])` ; `DB::table('clients_confies')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
7. $this->assertThrows(fn () => app(ConfierDesClientsAction::class)->handle($this->proprietaireDuCabinet($cabinet), $collaborateur, [$lien->id]), LogicException::class)
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clients_confies')->insert(['societe_id' => $cabinet->id, 'lien_id' => $etranger->id, 'user_id' => $collaborateur->id, 'confie_par' => $this->proprietaireDuCabinet($cabinet)->id, 'confie_par_nom' => 'x', 'created_at' => $maintenant])), QueryException::class)
9. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clients_confies')->insert(['societe_id' => $cabinet->id, 'lien_id' => $termine->id, 'user_id' => $collaborateur->id, 'confie_par' => $this->proprietaireDuCabinet($cabinet)->id, 'confie_par_nom' => 'x', 'created_at' => $maintenant])), QueryException::class, GardesDesCabinets::CLIENTS_CONFIES)
10. $this->assertSame(0, DB::table('clients_confies')->count())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_confier_suspendre_reactiver_retirer_un_collaborateur_inscrit_le_jet_130_dans_chaque_magasin_du_client`

- **Ligne** : 100
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $premier)` ; `$this->lierLeCabinet($cabinet, $deuxieme)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertSame([[null, 'actif'], ['actif', 'suspendu'], ['suspendu', 'actif'], ['actif', null],], array_map(fn (array $details): array => [$details['avant']['statut'] ?? null, $details['apres']['statut'] ?? null], $siens), $magasin->nom)
6. $this->assertSame('collaborateur', $siens[0]['apres']['role_societe'])
7. $this->assertSame(0, DB::table('clients_confies')->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_qui_n_est_plus_verifie_ne_confie_aucun_client`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(ConfierDesClientsAction::class)` ; `->handle($proprietaire, $collaborateur, [$lien->id])` ; `Livewire::test(FicheDuCollaborateur::class, ['record' => $collaborateur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(ConfierDesClientsAction::class)->handle($proprietaire, $collaborateur, [$lien->id]), AuthorizationException::class, CreerCollaborateurAction::MESSAGE_PROPRIETAIRE_DU_CABINET_SEUL)
5. $this->assertSame(0, DB::table('clients_confies')->count())
6. $this->assertCount($jet130, $this->modificationsDesDroits($magasin))
7. $this->assertCount(0, $this->entreesDAudit($cabinet, ActionAuditee::ClientsConfiesModifies))
8. $this->assertFalse($proprietaire->fresh()->can('confierDesClients', $collaborateur))
9. ->assertActionHidden('confierDesClients')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_ne_confie_rien`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(ConfierDesClientsAction::class)` ; `->handle($premier, $second, [$lien->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => app(ConfierDesClientsAction::class)->handle($premier, $second, [$lien->id]), AuthorizationException::class)
5. $this->assertFalse($premier->can('confierDesClients', $second))
6. $this->assertFalse($second->fresh()->peutOuvrir($magasin))
7. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
