# `tests/Feature/Cabinets/MagasinsOuvertsAuCabinetTest.php`

- **Sort du fichier** : adapter
- **Module** : 14 (15)
- **Objet** : Ce que le lien ouvre au cabinet chez son client.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 167 ; sorts : adapter 15

## `test_un_magasin_non_choisi_n_est_ni_liste_ni_ouvert_et_tous_les_magasins_couvre_les_futurs`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $lyon1)` ; `$this->regler($lien, [$lyon1->id])` ; `app(TenantContext::class)` ; `$this->regler($lien, null)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (15) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame([], collect($this->modificationsDesDroits($villeurbanne))->where('membre.id', $this->proprietaireDuCabinet($cabinet)->id)->all())
5. $this->assertTrue($compte->peutOuvrir($lyon1), $compte->name)
6. $this->assertFalse($compte->peutOuvrir($lyon2), $compte->name)
7. $this->assertFalse($compte->peutOuvrir($villeurbanne), $compte->name)
8. $this->assertSame(['Lyon 1'], $compte->magasinsAccessibles()->pluck('nom')->all())
9. $this->assertNull($compte->droitsDans($lyon2))
10. $this->assertNotNull($compte->droitsDans($lyon1))
11. $this->assertSame(['Lyon 1', 'Lyon 2', 'Villeurbanne'], $collaborateur->fresh()->magasinsAccessibles()->pluck('nom')->all())
12. $this->assertTrue($lien->fresh()->tous_les_magasins)
13. $this->assertSame([], $lien->fresh()->magasinsChoisis())
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_bord_et_la_fiche_du_client_ignorent_un_magasin_non_choisi`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `lierLeCabinet()`, `factureAEncaisser()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $lyon1)` ; `$this->regler($lien, [$lyon1->id])` ; `app(TableauDeBordDesClients::class)` ; `Livewire::test(FicheDuClient::class, ['record' => $lien->uuid])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame(1, $ligne['magasins'])
5. $this->assertSame([1, 12000], [$ligne['factures']['nombre'], $ligne['factures']['restant_du']])
6. $this->assertSame(['Lyon 1'], array_column(Livewire::test(FicheDuClient::class, ['record' => $lien->uuid])->instance()->magasins(), 'nom'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_un_magasin_ferme_son_acces_et_s_inscrit_au_jet_130_et_aux_deux_journaux`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $lyon1)` ; `$this->get(route('filament.app.pages.dashboard', ['tenant' => $lyon2]))` ; `app(TenantContext::class)` ; `$this->regler($lien, [$lyon1->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertOk()
5. ->assertNotFound()
6. $this->assertCount($jet130[0], $this->modificationsDesDroits($lyon1))
7. $this->assertSame($proprietaire->id, $dernier['membre']['id'])
8. $this->assertNotNull($dernier['avant'])
9. $this->assertNull($dernier['apres'])
10. $this->assertCount($jet130[1] + 1, $this->modificationsDesDroits($lyon2))
11. $this->assertSame($attendu, $entree->nouvelles_valeurs['magasins'], (string) $journal->raison_sociale)
12. $this->assertSame($lien->fresh()->autorisations(), $entree->nouvelles_valeurs['autorisations'])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_selection_vide_ou_un_magasin_d_une_autre_societe_sont_refuses`

- **Ligne** : 162
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `societeADeuxMagasins()`, `lierLeCabinet()`, `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $lyon1)` ; `app(TenantContext::class)` ; `$this->regler($lien, $magasins)` ; `$this->demanderLeRattachement($this->ouvrirUnCabinet(SocieteFactory::sirenFictif(), 'Hélène Roux'), $inscrite->societe, 'dirigeant@inscrite.test')` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDe($inscrite), $demande, null, [$inscrite->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinsOuvertsAuCabinetTest::societeADeuxMagasins() → TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertThrows(fn () => $this->regler($lien, $magasins), InvalidArgumentException::class, $message)
6. $this->assertTrue($lien->fresh()->tous_les_magasins)
7. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
8. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. $this->assertSame([false, [$inscrite->id]], [$demande->fresh()->tous_les_magasins, $demande->fresh()->magasinsChoisis()])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_selection_incoherente`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `societeADeuxMagasins()`, `ouvrirUneSociete()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $lyon1)` ; `DB::statement('SET CONSTRAINTS ALL IMMEDIATE')` ; `DB::table('magasins_cabinet')` ; `DB::table('liens_cabinet')` ; `DB::statement('SET CONSTRAINTS ALL DEFERRED')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ MagasinsOuvertsAuCabinetTest::societeADeuxMagasins() → TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins_cabinet')->insert($ligne($lyon1->id))), QueryException::class, GardesDesCabinets::MAGASINS.' : un lien qui ouvre tous les magasins n\'a pas de sélection')
6. $this->assertThrows($aLaValidation(fn () => DB::table('liens_cabinet')->where('id', $lien->id)->update(['tous_les_magasins' => false])), QueryException::class, GardesDesCabinets::SELECTION.' : un lien actif ou une déclaration ouvre tous les magasins du client, ou une sélection d\'au moins un magasin')
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins_cabinet')->insert($ligne((int) DB::table('magasins')->max('id') + 1000))), QueryException::class, 'magasins_cabinet_societe_id_magasin_id_foreign')
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins_cabinet')->insert($ligne($autre->id))), QueryException::class, 'magasins_cabinet_societe_id_magasin_id_foreign')
9. $this->assertThrows($aLaValidation(fn () => DB::table('magasins_cabinet')->where('lien_id', $lien->id)->delete()), QueryException::class, GardesDesCabinets::SELECTION)
10. $this->assertSame([$lyon1->id], $lien->fresh()->magasinsChoisis())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_autorisation_du_cabinet_utilisee_dans_un_magasin_non_choisi`

- **Ligne** : 222
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $lyon1)` ; `$this->regler($lien, [$lyon1->id])` ; `DB::table('inventaires_ouverture')` ; `DB::table('telechargements_documents')` ; `DB::selectOne('select compte_ouvre_le_magasin(?, ?) as ouvre', [$compte->id, $magasin->id])` ; `$this->regler($lien, [$lyon2->id])` ; `$this->regler($lien, null)` ; `$this->declarerSonExpertComptable($paris, SocieteFactory::sirenFictif())` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $inventaire($lyon2, $collaborateur)), QueryException::class, $refus)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $telechargement($collaborateur, [$lyon1->id, $lyon2->id])), QueryException::class, $refus)
6. $this->assertTrue($telechargement($collaborateur, [$lyon1->id]))
7. $this->assertSame([true, false, true, true], [$ouvre($collaborateur, $lyon1), $ouvre($collaborateur, $lyon2), $ouvre($this->proprietaireDuCabinet($cabinet), $lyon1), $ouvre($proprietaire, $lyon2)])
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('inventaires_ouverture')->where('id', $dansLyon1)->update(['valide_par' => $collaborateur->id])), QueryException::class, $refus)
9. $this->assertSame([true, true], [$ouvre($collaborateur, $lyon1), $ouvre($collaborateur, $lyon2)])
10. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
11. $this->assertSame([true, true, false], [$ouvre($marc, $paris), $ouvre($marc, $paris2), $ouvre($marc, $lyon1)])
12. $this->assertSame([true, false], [$ouvre($marc, $paris), $ouvre($marc, $paris2)])
13. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $inventaire($paris2, $marc)), QueryException::class, $refus)
14. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $inventaire($lyon2, $marc)), QueryException::class, $refus)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_la_validation_d_un_achat_dans_un_magasin_non_choisi`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id])` ; `app(TenantContext::class)` ; `->set($lyon2)` ; `app(CreerFactureAchatAction::class)` ; `->handle($proprietaire, Fournisseur::factory()->create(), [['produit_id' => Produit::factory()->create(['taux_tva' => 20])->id, 'quantite' => 2, 'pri…` ; `app(OperateurCourant::class)` ; `(new ReflectionMethod(ValiderFactureAchatAction::class, 'valider'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($marc->peutOuvrir($lyon2))
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): FactureAchat => $validerSansControle($marc)), QueryException::class, $refus)
4. $this->assertSame(StatutFactureAchat::Brouillon, $factureAchat->fresh()->statut)
5. $this->assertSame(0, DB::table('mouvements_stock')->where('cree_par', $marc->id)->count())
6. $this->assertSame(StatutFactureAchat::Validee, $validerSansControle($proprietaire)->statut)
7. $this->assertSame(1, DB::table('mouvements_stock')->where('magasin_id', $lyon2->id)->where('source_id', $factureAchat->id)->where('cree_par', $proprietaire->id)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_fiche_de_fournisseur_ecrite_dans_un_magasin_non_choisi`

- **Ligne** : 306
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id])` ; `app(TenantContext::class)` ; `->set($lyon1)` ; `app(CreerUneFicheAction::class)` ; `->handle($marc, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR'])` ; `->set($lyon2)` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'pays' => 'FR'])` ; `->fill(['telephone' => '0400000000'])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$marc->id, $marc->id, $marc->nomPourLHistorique(), $marc->nomPourLHistorique()], [$grossiste->cree_par, $grossiste->modifie_par, $grossiste->cree_par_nom, $grossiste->modifie_par_nom])
3. $this->assertStringStartsWith('Marc Petit (expert-comptable déclaré par la société', (string) $grossiste->cree_par_nom)
4. $this->assertSame([$proprietaire->id, $proprietaire->id], [$fiche->cree_par, $fiche->modifie_par])
5. $this->assertFalse($marc->peutOuvrir($lyon2))
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $ecrireSansControle($marc)), QueryException::class, $refus)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('fournisseurs')->insert(['societe_id' => $lyon1->societe_id, 'cree_dans_magasin_id' => $lyon2->id, 'modifie_dans_magasin_id' => $lyon2->id, 'nom' => 'Fiche forgée', 'pays' => 'FR', 'cree_par' => $marc->id, 'modifie_par' => $marc->id, 'created_at' => now(), 'updated_at' => now()])), QueryException::class, $refus)
8. $this->assertSame([null, 0], [$fiche->fresh()->telephone, DB::table('fournisseurs')->where('nom', 'Fiche forgée')->count()])
9. $this->assertTrue($ecrireSansControle($proprietaire))
10. $this->assertSame(['0400000000', $proprietaire->id], [$fiche->fresh()->telephone, Fournisseur::withTrashed()->whereKey($fiche->id)->value('modifie_par')])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_d_ecrire_une_fiche_de_fournisseur_au_nom_d_un_auteur_qui_n_ouvre_plus_le_magasin`

- **Ligne** : 350
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($lyon2)` ; `app(CreerUneFicheAction::class)` ; `->handle($marc, Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'pays' => 'FR'])` ; `$this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id])` ; `->fill(['telephone' => '0400000000'])` ; `app(OperateurCourant::class)` ; `$this->archiverLeFournisseurDeLaSociete($fiche->fresh(), $proprietaire)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$marc->id, $marc->id], [$fiche->cree_par, $fiche->modifie_par])
3. $this->assertFalse($marc->fresh()->peutOuvrir($lyon2))
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $fiche->fresh()->noterSonAuteur($marc)->fill(['telephone' => '0400000000'])->save()), QueryException::class, $refus)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $fiche->fresh()->fill(['telephone' => '0400000000'])->save()), QueryException::class, $refus)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): ?bool => app(OperateurCourant::class)->pendant($marc, fn (): ?bool => tap($fiche->fresh(), fn (Fournisseur $relue): bool => $relue->noterSonAuteur($marc)->save())->deleteQuietly())), QueryException::class, $refusDeLArchivage)
7. $this->assertSame([null, null, $marc->id], [$fiche->fresh()->telephone, Fournisseur::withTrashed()->whereKey($fiche->id)->value('deleted_at'), $fiche->fresh()->modifie_par])
8. $this->assertTrue($fiche->fresh()->noterSonAuteur($proprietaire)->fill(['telephone' => '0400000000'])->save())
9. $this->assertSame(['0400000000', $proprietaire->id, true], [$fiche->fresh()->telephone, Fournisseur::withTrashed()->whereKey($fiche->id)->value('modifie_par'), Fournisseur::withTrashed()->findOrFail($fiche->id)->trashed()])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_expert_comptable_modifie_dans_un_magasin_ouvert_une_fiche_creee_dans_un_magasin_ferme_a_lui`

- **Ligne** : 384
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id])` ; `app(TenantContext::class)` ; `->set($lyon2)` ; `app(CreerUneFicheAction::class)` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'pays' => 'FR'])` ; `->set($lyon1)` ; `app(ModifierUneFicheAction::class)` ; `->handle($marc, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon2->id, $lyon2->id], [$fiche->cree_dans_magasin_id, $fiche->modifie_dans_magasin_id])
3. $this->assertFalse($marc->peutOuvrir($lyon2))
4. $this->assertTrue($marc->peutOuvrir($lyon1))
5. $this->assertSame('0400000000', $modifiee->telephone)
6. $this->assertSame([$lyon2->id, $lyon1->id, $marc->id], [$relue->cree_dans_magasin_id, $relue->modifie_dans_magasin_id, $relue->modifie_par])
7. $this->assertSame($proprietaire->id, $relue->cree_par)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_l_auteur_d_une_ecriture_dans_un_magasin_qui_ne_lui_est_pas_ouvert_quel_que_soit_le_magasin_de_la_creation`

- **Ligne** : 416
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id])` ; `app(TenantContext::class)` ; `->set($lyon1)` ; `app(CreerUneFicheAction::class)` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR'])` ; `DB::table('fournisseurs')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon1->id, $lyon1->id], [$fiche->cree_dans_magasin_id, $fiche->modifie_dans_magasin_id])
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('fournisseurs')->where('id', $fiche->id)->update(['modifie_par' => $marc->id, 'modifie_dans_magasin_id' => $lyon2->id])), QueryException::class, $refus)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('fournisseurs')->insert($ligne('Forgé 1', $lyon1->id, $lyon2->id))), QueryException::class, $refus)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('fournisseurs')->insert($ligne('Forgé 2', $lyon2->id, $lyon1->id))), QueryException::class, $refus)
6. $this->assertSame([0, $proprietaire->id], [DB::table('fournisseurs')->whereIn('nom', ['Forgé 1', 'Forgé 2'])->count(), DB::table('fournisseurs')->where('id', $fiche->id)->value('modifie_par')])
7. $this->assertTrue(DB::table('fournisseurs')->insert($ligne('Grossiste de Lyon 1', $lyon1->id, $lyon1->id)))
8. $this->assertSame(1, DB::table('fournisseurs')->where('nom', 'Grossiste de Lyon 1')->count())
9. $this->assertSame(1, DB::table('fournisseurs')->where('id', $fiche->id)->update(['modifie_par' => $marc->id, 'modifie_dans_magasin_id' => $lyon1->id]))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_creation_d_une_fiche_ne_se_deplace_pas_vers_un_magasin_que_le_client_n_ouvre_pas_a_son_auteur`

- **Ligne** : 455
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $lyon1->societe_id)->sole(), [$lyon1->id])` ; `app(TenantContext::class)` ; `->set($lyon1)` ; `app(CreerUneFicheAction::class)` ; `->handle($marc, Fournisseur::class, ['nom' => 'Grossiste de l\'expert-comptable', 'pays' => 'FR'])` ; `DB::table('fournisseurs')` ; `DB::statement('alter table fournisseurs disable trigger fournisseurs_cree_dans_magasin_id_figee')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$marc->id, $lyon1->id], [(int) DB::table('fournisseurs')->where('id', $fiche->id)->value('cree_par'), (int) DB::table('fournisseurs')->where('id', $fiche->id)->value('cree_dans_magasin_id')])
3. $this->assertThrows($this->dansUnPointDeSauvegarde($deplacerSaCreation), QueryException::class, 'fournisseurs.cree_dans_magasin_id : valeur figée, changement refusé')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(function () use ($deplacerSaCreation): int { DB::statement('alter table fournisseurs disable trigger fournisseurs_cree_dans_magasin_id_figee'); return $deplacerSaCreation(); }), QueryException::class, $refusDeLaGarde)
5. $this->assertSame('O', $actif())
6. $this->assertSame($lyon1->id, (int) DB::table('fournisseurs')->where('id', $fiche->id)->value('cree_dans_magasin_id'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_sans_lien_actif_ou_un_expert_comptable_dont_la_declaration_a_pris_fin_n_ecrit_aucune_fiche`

- **Ligne** : 490
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $lyon1)` ; `app(TenantContext::class)` ; `->set($lyon1)` ; `app(CreerUneFicheAction::class)` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR'])` ; `DB::table('fournisseurs')` ; `app(MettreFinAuLienAction::class)` ; `->handle($proprietaire, $lien)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertTrue($ecrire($lyon1, $collaborateur, 'Grossiste du cabinet'))
5. $this->assertSame(1, $modifier($lyon1, $collaborateur))
6. $this->assertFalse($collaborateur->fresh()->peutOuvrir($lyon1))
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $ecrire($lyon1, $collaborateur, 'Grossiste refusé')), QueryException::class, $refus)
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => $modifier($lyon1, $collaborateur)), QueryException::class, $refus)
9. $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($collaborateur->fresh(), $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']), AuthorizationException::class)
10. $this->assertSame([0, 1], [DB::table('fournisseurs')->where('nom', 'Grossiste refusé')->count(), DB::table('fournisseurs')->where('id', $fiche->id)->where('modifie_par', $collaborateur->id)->count()])
11. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
12. $this->assertTrue($ecrire($paris, $marc, 'Grossiste du comptable'))
13. $this->assertFalse($marc->fresh()->peutOuvrir($paris))
14. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => $ecrire($paris, $marc, 'Grossiste refusé du comptable')), QueryException::class, $refus)
15. $this->assertSame(0, DB::table('fournisseurs')->where('nom', 'Grossiste refusé du comptable')->count())
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_garde_refuse_une_colonne_du_magasin_absente_a_l_ecriture_et_a_la_pose`

- **Ligne** : 548
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('CREATE TABLE essai_garde (id bigserial primary key, cree_par bigint)')` ; `DB::statement('CREATE TRIGGER essai BEFORE INSERT OR UPDATE ON essai_garde FOR EACH ROW EXECUTE FUNCTION garde_'.GardesDesCabinets::MAGASINS_OUVERTS.…` ; `DB::table('essai_garde')` ; `DB::statement('ALTER TABLE fournisseurs DROP COLUMN modifie_dans_magasin_id CASCADE')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('essai_garde')->insert(['cree_par' => $marc->id])), QueryException::class, 'la colonne du magasin de l\'auteur manque à cette table')
3. $this->assertSame(0, DB::table('essai_garde')->count())
4. $this->assertThrows(fn () => GardesDesCabinets::poserLesMagasinsOuverts('fournisseurs'), LogicException::class, 'La garde des magasins ouverts de fournisseurs lit modifie_par et modifie_dans_magasin_id, que la table n\'a pas.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_table_ou_un_compte_agit_dans_un_magasin_porte_la_garde_des_magasins_ouverts`

- **Ligne** : 581
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::select('select c.relname as table_, pg_get_triggerdef(t.oid) as definition from pg_trigger t join pg_class c on c.oid = t.tgrelid where t.tgname …` ; `->keys()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (7) :

~~~~~
1. $this->assertEqualsCanonicalizing(array_keys(GardesDesCabinets::AUTEURS_DANS_UN_MAGASIN), $declencheurs->keys()->all())
2. $this->assertSame(['fournisseurs' => 'modifie_par'], GardesDesCabinets::AUTEUR_DE_CHAQUE_ECRITURE)
3. $this->assertSame(['fournisseurs' => ['cree_par' => 'cree_dans_magasin_id', 'modifie_par' => 'modifie_dans_magasin_id']], GardesDesCabinets::MAGASIN_DE_L_AUTEUR)
4. $this->assertStringContainsString($aChaqueEcriture === null ? 'BEFORE INSERT OR UPDATE OF '.implode(', ', $colonnes).' ON public.'.$table : 'BEFORE INSERT OR UPDATE ON public.'.$table, (string) $declencheurs[$table])
5. $this->assertStringEndsWith("garde_magasins_ouverts_a_l_expert_comptable('".implode("', '", array_map(fn (string $colonne): string => ($colonne === $aChaqueEcriture ? '*' : '').$colonne.(isset(GardesDesCabinets::MAGASIN_DE_L_AUTEUR[$table][$colonne]) ? ':'.GardesDesCabinets::MAGASIN_DE_L_AUTEUR[$table][$colonne] : ''), $colonnes))."')", (string) $declencheurs[$table])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
