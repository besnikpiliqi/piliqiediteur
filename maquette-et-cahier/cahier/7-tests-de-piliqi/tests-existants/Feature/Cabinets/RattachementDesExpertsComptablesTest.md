# `tests/Feature/Cabinets/RattachementDesExpertsComptablesTest.php`

- **Sort du fichier** : adapter
- **Module** : 14 (35)
- **Objet** : Expert-comptable déclaré de la société et ses lectures.
- **Tests** : 35 ; **assertions** (développées dans les aides) : 347 ; sorts : adapter 31, garder 4

## `test_quand_le_cabinet_du_siren_devient_verifie_la_declaration_devient_le_lien_avec_les_memes_autorisations_sans_copie`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin, autorisations: $autorisations)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([EtatDuLien::Actif, $cabinet->id, OrigineDuLien::DeclarationDuClient], [$lien->etat, $lien->cabinet_id, $lien->origine])
5. $this->assertNotNull($lien->actif_depuis)
6. $this->assertSame($lignes, DB::table('autorisations_cabinet')->where('lien_id', $lien->id)->orderBy('autorisation')->get(['autorisation', DB::raw('xmin::text AS version')])->toJson())
7. $this->assertNotContains('client.view', app(TenantContext::class)->runAsSociete($magasin->societe, fn (): array => $lien->autorisations()))
8. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->count())
9. $this->assertTrue($this->proprietaireDuCabinet($cabinet)->peutOuvrir($magasin))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_rattachement_les_comptes_d_expert_comptable_sont_retires_avec_leur_historique_et_leurs_liens_effaces`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([StatutCompte::Retire, null], [$compte->statut, $compte->statut_change_par])
5. $this->assertFalse($compte->peutOuvrir($magasin))
6. $this->assertNull(CompteExpertComptable::query()->withoutGlobalScopes()->where('user_id', $compte->id)->firstOrFail()->jeton_expire_le)
7. $this->assertSame($identifiant, $marc->fresh()->identifiantDeConnexion())
8. $this->assertSame('expert_comptable', $marc->fresh()->role_societe->value)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rattachement_s_inscrit_au_jet_130_de_chaque_magasin_et_aux_journaux_des_deux_societes`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertIsArray($retire)
5. $this->assertNotNull($retire['avant'])
6. $this->assertNull($retire['apres'])
7. $this->assertNotNull($nouvelles->firstWhere('membre.id', $proprietaire->id)['apres'] ?? null)
8. $this->assertSame((string) $cabinet->siren, $rattache->nouvelles_valeurs['cabinet']['siren'])
9. $this->assertArrayHasKey($marc->id, $rattache->nouvelles_valeurs['droits'])
10. $this->assertSame([OrigineDuLien::DeclarationDuClient->value, 'declarees', 'tous'], [$active->nouvelles_valeurs['origine'], $active->nouvelles_valeurs['autorisations'], $active->nouvelles_valeurs['magasins']])
11. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::LienActive))
12. $this->assertCount(0, $this->entreesDAudit($cabinet, ActionAuditee::ExpertComptableRattache))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_rattachement_aucun_avis_ni_journal_d_audit_du_cabinet_ne_nomme_les_comptes_fermes`

- **Ligne** : 144
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertStringNotContainsString('Marc Petit', $journal)
5. $this->assertStringNotContainsString('"'.$marc->id.'"', $journal)
6. $this->assertStringNotContainsString('Marc Petit', $avis)
7. $this->assertStringContainsString('Nouveau client relié', $avis)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rattachement_previent_les_deux_proprietaires_et_les_personnes_dont_le_compte_est_ferme`

- **Ligne** : 159
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `ouvrirUnCabinet()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame('Votre expert-comptable a rejoint PILIQI', $avis->data['title'])
5. $this->assertStringContainsString('Marc Petit, Sophie Lenoir', $avis->data['body'])
6. $this->assertStringContainsString('mettez fin au lien', $avis->data['body'])
7. $this->assertSame(1, $this->proprietaireDuCabinet($cabinet)->notifications()->where('data->title', 'Nouveau client relié')->count())
8. Mail::assertQueued(CompteDExpertComptableFermeMail::class, 2)
9. Mail::assertQueued(CompteDExpertComptableFermeMail::class, fn (CompteDExpertComptableFermeMail $mail): bool => $mail->hasTo('sophie.lenoir@petit-associes.test') && str_contains($mail->render(), 'quelqu\'un s\'est peut-être inscrit à sa place') && ! str_contains($mail->render(), 'identifiant'))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_declaration_dont_toutes_les_personnes_sont_suspendues_ne_se_rattache_pas`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
5. $this->assertCount(0, $this->entreesDAudit($cabinet, ActionAuditee::LienActive))
6. $this->assertSame(0, $this->proprietaireDuCabinet($cabinet)->notifications()->where('data->title', 'Nouveau client relié')->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_reactiver_ou_reintegrer_une_personne_relance_le_rattachement`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `$this->declarerSonExpertComptable($autre, siren: '000000935', nom: 'Luc Moreau', email: 'luc.moreau@audit-conseil.test')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
5. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->lienDe($magasin->societe)->etat, $this->lienDe($magasin->societe)->cabinet_id])
6. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
7. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
8. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
9. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
10. $this->assertSame(EtatDuLien::Declare, $this->declaration($autre->societe)->etat)
11. $this->assertSame([EtatDuLien::Actif, $second->id], [$this->lienDe($autre->societe)->etat, $this->lienDe($autre->societe)->cabinet_id])
12. $this->assertSame([StatutCompte::Retire, StatutCompte::Retire], [$luc->fresh()->statut, $sophie->fresh()->statut])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_qui_n_est_pas_entierement_verifie_ne_rattache_rien_et_n_apprend_rien`

- **Ligne** : 219
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireUneSociete()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->saisirLeCodeDuCourrier($cabinet)` ; `app(AnnuaireDeLOrdre::class)` ; `app(VerifierLOrdreAction::class)` ; `->handle($proprietaire, $cabinet->fresh(), ['numero_ordre' => '75-00943', 'conseil_regional' => FauxAnnuaireDeLOrdre::CONSEIL_DU_CABINET_DE_TEST])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
4. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('cabinet_id', $cabinet->id)->count())
5. $this->assertCount(0, $this->entreesDAudit($cabinet->fresh(), ActionAuditee::LienActive))
6. $this->assertSame(0, $this->proprietaireDuCabinet($cabinet)->notifications()->where('data->title', 'Nouveau client relié')->count())
7. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->lienDe($magasin->societe)->etat, $this->lienDe($magasin->societe)->cabinet_id])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rattachement_retire_les_demandes_en_cours_entre_la_societe_et_ce_cabinet`

- **Ligne** : 240
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, (string) $magasin->societe->siren, 'contact@boulangerie.test', self::MOT_DE_PASSE_CHOISI)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Retire, $demande->fresh()->etat)
5. $this->assertNull($demande->fresh()->getAttribute('jeton_hache'))
6. $this->assertSame(EtatDuLien::Actif, $this->lienDe($magasin->societe)->etat)
7. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienRetiree))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_rattachement_rejoue_ne_change_rien`

- **Ligne** : 259
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RattacherUneDeclarationAction::class)` ; `->handle($declaration->id, $cabinet->id)` ; `(new RattacherUneDeclaration($declaration->id, $cabinet->id))` ; `->handle(app(RattacherUneDeclarationAction::class))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse(app(RattacherUneDeclarationAction::class)->handle($declaration->id, $cabinet->id))
5. $this->assertSame($avant, $this->instantaneDesTables('liens_cabinet', 'users', 'journal_audit', 'notifications'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tache_horaire_rattrape_un_rattachement_manque`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:rattacher-experts-comptables')` ; `(new RattacherLesDeclarationsDuSiren(FauxRepertoireSirene::SIREN_CABINET))` ; `->handle(app(ExpertsComptablesDeclares::class))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
5. Bus::assertDispatched(RattacherLesDeclarationsDuSiren::class, fn (RattacherLesDeclarationsDuSiren $job): bool => $job->siren === FauxRepertoireSirene::SIREN_CABINET)
6. ->assertSuccessful()
7. Bus::assertDispatchedTimes(RattacherLesDeclarationsDuSiren::class, 3)
8. $this->assertSame(EtatDuLien::Actif, $this->lienDe($magasin->societe)->etat)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_designer_le_cabinet_declare_le_rattache_aussitot_au_nom_du_proprietaire`

- **Ligne** : 290
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DesignerUnCabinetAction::class)` ; `->handle($proprietaire, $magasin->societe, $cabinet)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Declare, $declaration->fresh()->etat)
5. $this->assertSame([$declaration->id, EtatDuLien::Actif, $cabinet->id], [$lien->id, $lien->etat, $lien->cabinet_id])
6. $this->assertSame([StatutCompte::Retire, $proprietaire->id], [$marc->fresh()->statut, $marc->fresh()->statut_change_par])
7. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->whereIn('etat', [EtatDuLien::DemandeParLeClient->value, EtatDuLien::DemandeParLeCabinet->value])->count())
8. $this->assertSame($proprietaire->id, collect($this->entreesDAudit($magasin->societe, ActionAuditee::ExpertComptableRattache))->sole()->getAttribute('auteur_id'))
9. $this->assertSame(0, $proprietaire->notifications()->where('data->title', 'Votre expert-comptable a rejoint PILIQI')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_accepter_la_demande_du_cabinet_du_siren_declare_rattache_la_declaration_avec_ses_autorisations`

- **Ligne** : 310
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin, autorisations: $autorisations)` ; `app(TenantContext::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, (string) $magasin->societe->siren, 'contact@boulangerie.test', self::MOT_DE_PASSE_CHOISI)` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($proprietaire, $demande)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([$declaration->id, EtatDuLien::Actif, $cabinet->id], [$lien->id, $lien->etat, $lien->cabinet_id])
5. $this->assertSame($attendues, app(TenantContext::class)->runAsSociete($magasin->societe, fn (): array => $lien->autorisations()))
6. $this->assertSame(EtatDuLien::Retire, $demande->fresh()->etat)
7. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_accepter_en_ajustant_la_demande_du_cabinet_declare_part_de_la_declaration_et_n_elargit_rien`

- **Ligne** : 340
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(RattachementDUnCabinet::class, ['lien' => $demande->uuid])` ; `->mountAction('accepterEnAjustant')` ; `->callMountedAction()` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RattachementDesExpertsComptablesTest::demandeDuCabinetDeclareSansClientsNiDevisPourLyon2() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ RattachementDesExpertsComptablesTest::demandeDuCabinetDeclareSansClientsNiDevisPourLyon2() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RattachementDesExpertsComptablesTest::demandeDuCabinetDeclareSansClientsNiDevisPourLyon2() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Declare, $declaration->fresh()->etat) ⟵ RattachementDesExpertsComptablesTest::demandeDuCabinetDeclareSansClientsNiDevisPourLyon2()
5. ->assertSeeText('avec les autorisations et les magasins de votre déclaration')
6. ->assertActionDataSet(['portee' => CabinetComptable::SELECTION_DE_MAGASINS, 'magasins' => [(string) $lyon2->id], 'consultations' => PermissionRegistry::casesDuCabinet($attendues), 'achats' => [], 'telechargements' => [],])
7. ->assertHasNoActionErrors()
8. $this->assertSame([EtatDuLien::Actif, false], [$lien->etat, $lien->tous_les_magasins])
9. $this->assertSame($attendues, app(TenantContext::class)->runAsSociete($client, fn (): array => $lien->autorisations()))
10. $this->assertSame([$lyon2->id], $lien->magasinsChoisis())
11. $this->assertNotContains(PermissionRegistry::CLIENT_VIEW, $attendues)
12. $this->assertNotContains(PermissionRegistry::DEVIS_VIEW, $attendues)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_accepter_la_demande_du_cabinet_declare_dit_et_garde_les_autorisations_et_les_magasins_de_la_declaration`

- **Ligne** : 370
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `lierLeCabinet()`, `ouvrirUnCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(RattachementDUnCabinet::class, ['lien' => $demande->uuid])` ; `->mountAction('accepterParDefaut')` ; `->callMountedAction()` ; `app(TenantContext::class)` ; `$this->lierLeCabinet($this->ouvrirUnCabinet(SocieteFactory::sirenFictif(), 'Paul Garnier'), $autre)` ; `$this->demanderLeRattachement($cabinet, $autre->societe, 'contact@atelier.test')` ; `Livewire::test(RattachementDUnCabinet::class, ['lien' => $autreDemande->uuid])` ; `->mountAction('accepterEnAjustant')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RattachementDesExpertsComptablesTest::demandeDuCabinetDeclareSansClientsNiDevisPourLyon2() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ RattachementDesExpertsComptablesTest::demandeDuCabinetDeclareSansClientsNiDevisPourLyon2() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ RattachementDesExpertsComptablesTest::demandeDuCabinetDeclareSansClientsNiDevisPourLyon2() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Declare, $declaration->fresh()->etat) ⟵ RattachementDesExpertsComptablesTest::demandeDuCabinetDeclareSansClientsNiDevisPourLyon2()
5. ->assertActionHasLabel('accepterParDefaut', 'Accepter avec les autorisations de votre déclaration')
6. ->assertSeeText('Ce cabinet consultera le magasin Lyon 2, avec les autorisations de votre déclaration : '.implode(', ', PermissionRegistry::libellesDe($attendues)).'.')
7. ->assertDontSeeText('Clients : voir')
8. $this->assertSame([EtatDuLien::Actif, false, [$lyon2->id]], [$lien->etat, $lien->tous_les_magasins, $lien->magasinsChoisis()])
9. $this->assertSame($attendues, app(TenantContext::class)->runAsSociete($client, fn (): array => $lien->autorisations()))
10. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
11. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
12. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
13. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
14. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
15. ->assertActionHasLabel('accepterParDefaut', 'Accepter avec les autorisations par défaut')
16. ->assertSeeText('Ce cabinet consultera tous vos magasins, présents et futurs : '.implode(', ', PermissionRegistry::libellesDe(PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce))).'.')
17. ->assertActionDataSet(CabinetComptable::etatParDefaut(TypeDActivite::Commerce))
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_plusieurs_societes_qui_declarent_le_meme_siren_sont_rattachees_chacune_dans_sa_transaction`

- **Ligne** : 401
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->lienDe($magasin->societe)->etat, $this->lienDe($magasin->societe)->cabinet_id])
6. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::LienActive))
7. $this->assertCount(2, $this->entreesDAudit($cabinet, ActionAuditee::LienActive))
8. $this->assertSame(2, $this->proprietaireDuCabinet($cabinet)->notifications()->where('data->title', 'Nouveau client relié')->count())
9. $this->assertStringNotContainsString('Sophie Lenoir', json_encode($this->entreesDAudit($boulangerie->societe, ActionAuditee::ExpertComptableRattache)[0]->nouvelles_valeurs, JSON_THROW_ON_ERROR))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rattachement_garde_le_choix_des_magasins_de_la_declaration`

- **Ligne** : 420
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::transaction(function () use ($declaration, $lyon1): void { $relue = LienCabinet::query()->lockForUpdate()->findOrFail($declaration->id); $relue->…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($this->lienDe($lyon1->societe)->tous_les_magasins)
5. $this->assertTrue($proprietaire->fresh()->peutOuvrir($lyon1))
6. $this->assertFalse($proprietaire->fresh()->peutOuvrir($lyon2))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fin_du_lien_ne_d_un_rattachement_ne_rouvre_ni_la_declaration_ni_les_comptes`

- **Ligne** : 439
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(MettreFinAuLienAction::class)` ; `->handle($this->proprietaireDe($magasin), $lien)` ; `app(TenantContext::class)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Termine, $lien->fresh()->etat)
5. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->where('etat', EtatDuLien::Declare->value)->count())
6. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
7. $this->assertFalse($marc->fresh()->peutOuvrir($magasin))
8. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->reintegrerLExpertComptable($this->proprietaireDe($magasin), $marc->fresh()), AuthorizationException::class)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rattachement_part_de_la_saisie_du_code_de_la_verification_de_l_ordre_et_du_constat_de_l_editeur`

- **Ligne** : 462
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `inscrireLeCabinetDuSiren()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($cabinet)` ; `$this->verifierLOrdre($cabinet, $proprietaire)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ RattachementDesExpertsComptablesTest::inscrireLeCabinetDuSiren()
3. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
7. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($magasin->societe)->etat, $this->declaration($magasin->societe)->cabinet_id])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_job_de_la_premiere_validation_ne_rattache_rien_et_celui_de_la_seconde_rattache`

- **Ligne** : 500
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireLeCabinetDuSiren()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin, siren: $siren, email: "personne-{$siren}@cabinet.test")` ; `$this->saisirLeCodeDuCourrier($cabinet)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ RattachementDesExpertsComptablesTest::inscrireLeCabinetDuSiren()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat, $ordre)
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($magasin->societe)->etat, $this->declaration($magasin->societe)->cabinet_id], $ordre)
7. $this->assertCount(3, Bus::dispatched(RattacherLesDeclarationsDuSiren::class)->filter(fn (RattacherLesDeclarationsDuSiren $tache): bool => $tache->siren === $siren), $ordre)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_radie_puis_constate_par_l_editeur_rattache_les_declarations_en_attente`

- **Ligne** : 520
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RetirerLInscriptionALOrdreAction::class)` ; `->handle($cabinet->fresh(), $this->editeur(), 'Radiation constatée au tableau de l\'Ordre le 02/11/2026.')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
5. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($magasin->societe)->etat, $this->declaration($magasin->societe)->cabinet_id])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_suspendu_ne_rattache_rien_et_la_tache_horaire_rattache_des_sa_reactivation`

- **Ligne** : 538
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('societes')` ; `$this->artisan('app:rattacher-experts-comptables')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertSuccessful()
5. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
6. ->assertSuccessful()
7. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($magasin->societe)->etat, $this->declaration($magasin->societe)->cabinet_id])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_declaration_d_une_societe_suspendue_se_rattache_et_reste_en_lecture_seule`

- **Ligne** : 559
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('societes')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($magasin->societe)->etat, $this->declaration($magasin->societe)->cabinet_id])
5. $this->assertTrue($magasin->societe->fresh()->estEnLectureSeule())
6. $this->assertTrue($magasin->fresh()->estEnLectureSeule())
7. $this->assertTrue($this->proprietaireDuCabinet($cabinet)->peutOuvrir($magasin->fresh()))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avis_et_l_e_mail_du_rattachement_disent_quoi_faire_si_le_cabinet_n_est_pas_le_bon`

- **Ligne** : 573
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertStringContainsString('Si ce n\'est pas votre expert-comptable, mettez fin au lien dans « Cabinet comptable » et prévenez l\'éditeur de PILIQI.', $avis->data['body'])
5. Mail::assertQueued(CompteDExpertComptableFermeMail::class, fn (CompteDExpertComptableFermeMail $mail): bool => str_contains(html_entity_decode($mail->render(), ENT_QUOTES), 'Si votre cabinet n\'a pas ouvert d\'espace sur '.config('app.name').', prévenez aussitôt') && str_contains($mail->render(), 'contact@piliqi.test') && str_contains(html_entity_decode($mail->render(), ENT_QUOTES), 'quelqu\'un s\'est peut-être inscrit à sa place'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_le_rattachement_seul_le_proprietaire_du_cabinet_voit_le_client_jusqu_a_ce_qu_il_le_confie`

- **Ligne** : 588
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertTrue($this->proprietaireDuCabinet($cabinet)->peutOuvrir($magasin))
5. $this->assertFalse($collaborateur->fresh()->peutOuvrir($magasin))
6. $this->assertTrue($collaborateur->fresh()->peutOuvrir($magasin))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_rattachement_le_client_parait_dans_l_espace_du_cabinet_avec_l_origine_de_son_lien`

- **Ligne** : 603
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-09 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListClientsDuCabinet::class)` ; `Livewire::test(FicheDuClient::class, ['record' => $lien->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertCanSeeTableRecords([$lien])
5. ->assertSee('BOULANGERIE BERNARD')
6. ->assertSee('09/11/2026')
7. ->assertSee(OrigineDuLien::DeclarationDuClient->getLabel())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rattachement_d_un_siren_envoie_un_job_par_declaration_et_l_echec_d_une_societe_n_arrete_pas_les_autres`

- **Ligne** : 622
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($premier)` ; `$this->declarerSonExpertComptable($second, email: 'luc.moreau@petit-associes.test')` ; `app(ChangerStatutCompteAction::class)` ; `(new RattacherLesDeclarationsDuSiren(FauxRepertoireSirene::SIREN_CABINET))` ; `->handle(app(ExpertsComptablesDeclares::class))` ; `->handle(app(RattacherUneDeclarationAction::class))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame([$this->declaration($premier->societe)->id, $this->declaration($second->societe)->id], $taches->map(fn (RattacherUneDeclaration $tache): int => $tache->declarationId)->sort()->values()->all())
6. $this->assertSame([EtatDuLien::Declare, EtatDuLien::Actif], [$this->declaration($premier->societe)->etat, $this->declaration($second->societe)->etat])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_job_d_une_declaration_rattache_si_le_cabinet_est_devenu_verifie_entre_temps`

- **Ligne** : 644
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireLeCabinetDuSiren()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($cabinet)` ; `->handle(app(RattacherUneDeclarationAction::class))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ RattachementDesExpertsComptablesTest::inscrireLeCabinetDuSiren()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDuLien::Declare, $this->declaration($magasin->societe)->etat)
5. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($magasin->societe)->etat, $this->declaration($magasin->societe)->cabinet_id])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_rattachement_ne_laisse_aucune_trace_du_visiteur_dans_les_journaux_des_deux_societes`

- **Ligne** : 668
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RattacherUneDeclarationAction::class)` ; `->handle($declaration->id, $cabinet->id)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertSee('oui')
6. $this->assertSame(EtatDuLien::Actif, $declaration->fresh()->etat)
7. $this->assertSame(0, DB::table('traces_audit')->where('ip', '203.0.113.7')->orWhere('agent_utilisateur', 'Navigateur du visiteur')->count())
8. $this->assertSame(0, DB::table('traces_evenements')->where('ip', '203.0.113.7')->orWhere('agent_utilisateur', 'Navigateur du visiteur')->count())
9. $this->assertNotEmpty($this->entreesDAudit($magasin->societe, ActionAuditee::LienActive))
10. $this->assertNotEmpty($this->entreesDAudit($cabinet, ActionAuditee::LienActive))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seules_les_declarations_du_siren_du_cabinet_se_rattachent`

- **Ligne** : 686
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($avecLeSiren)` ; `$this->declarerSonExpertComptable($avecUnAutre, siren: '000000927', email: 'luc.moreau@audit-conseil.test')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($avecLeSiren->societe)->etat, $this->declaration($avecLeSiren->societe)->cabinet_id])
6. $this->assertSame([EtatDuLien::Declare, null], [$this->declaration($avecUnAutre->societe)->etat, $this->declaration($avecUnAutre->societe)->cabinet_id])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_portee_des_cabinets_verifies_la_garde_du_rattachement_et_est_un_cabinet_verifie_disent_la_meme_chose`

- **Ligne** : 705
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('comptes_expert_comptable')` ; `DB::table('users')` ; `->select('user_id')` ; `DB::transaction(function () use ($changement, $verifie, $etat, $cabinet, $declaration): void { if ($changement !== []) { [$table, $cle, $colonne, $va…` ; `DB::table($table)` ; `DB::table('liens_cabinet')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame($verifie, Societe::query()->cabinetsVerifies()->whereKey($cabinet->id)->exists(), "portée, {$etat}")
5. $this->assertSame($verifie, Societe::query()->findOrFail($cabinet->id)->estUnCabinetVerifie(), "estUnCabinetVerifie(), {$etat}")
6. $this->assertSame($verifie, $accepte, "garde, {$etat}")
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_geste_qui_peut_rendre_un_cabinet_verifie_envoie_le_rattachement`

- **Ligne** : 758
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `inscrireLeCabinetDuSiren()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($cabinet)` ; `$this->verifierLOrdre($cabinet, $proprietaire)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ RattachementDesExpertsComptablesTest::inscrireLeCabinetDuSiren()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. Bus::assertDispatchedTimes(RattacherLesDeclarationsDuSiren::class, 1)
4. Bus::assertDispatchedTimes(RattacherLesDeclarationsDuSiren::class, 2)
5. Bus::assertDispatchedTimes(RattacherLesDeclarationsDuSiren::class, 3)
6. Bus::assertDispatched(RattacherLesDeclarationsDuSiren::class, $estPourLeSiren)
7. $this->assertCount(3, Bus::dispatched(RattacherLesDeclarationsDuSiren::class)->filter($estPourLeSiren))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_declaration_et_chaque_remplacement_envoient_le_rattachement_du_siren_declare`

- **Ligne** : 774
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->declarerSonExpertComptable($magasin, siren: '000000927', email: 'luc.moreau@audit-conseil.test', remplacer: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Bus::assertDispatched(RattacherLesDeclarationsDuSiren::class, fn (RattacherLesDeclarationsDuSiren $tache): bool => $tache->siren === FauxRepertoireSirene::SIREN_CABINET)
3. Bus::assertDispatched(RattacherLesDeclarationsDuSiren::class, fn (RattacherLesDeclarationsDuSiren $tache): bool => $tache->siren === '000000927')
4. Bus::assertDispatchedTimes(RattacherLesDeclarationsDuSiren::class, 2)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_messagerie_en_panne_apres_le_rattachement_ne_perd_ni_l_avis_ni_l_e_mail_de_fermeture`

- **Ligne** : 794
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChannelManager::class)` ; `app(RattacherUneDeclarationAction::class)` ; `->handle($this->declaration($magasin->societe)->id, $cabinet->id)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(MailFake::class, $messagerie)
5. $this->assertTrue(app(RattacherUneDeclarationAction::class)->handle($this->declaration($magasin->societe)->id, $cabinet->id))
6. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($magasin->societe)->etat, $this->declaration($magasin->societe)->cabinet_id])
7. $this->assertSame(['database', 'database', 'mail', 'mail'], $avis->map(fn (SendQueuedNotifications $tache): string => $tache->channels[0])->sort()->values()->all())
8. $this->assertCount(1, $fermetures)
9. $this->assertSame(1, $echecs)
10. $this->assertSame(0, $transport->messages()->count())
11. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->where('data->title', 'Votre expert-comptable a rejoint PILIQI')->count())
12. $this->assertInstanceOf(ArrayTransport::class, $transport)
13. $this->assertSame(['marc.petit@petit-associes.test'], $transport->messages()->slice($avant)->map(fn (SentMessage $envoi): string => $envoi->getEnvelope()->getRecipients()[0]->getAddress())->values()->all())
14. $this->assertSame(1, $this->proprietaireDe($magasin)->notifications()->where('data->title', 'Votre expert-comptable a rejoint PILIQI')->count())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_dont_le_siren_est_corrige_rattache_les_declarations_de_son_nouveau_siren_une_fois_reverifie_et_garde_ses_liens`

- **Ligne** : 859
- **Sort** : garder
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $client)` ; `$this->declarerSonExpertComptable($declarante, siren: $sirenCorrect, email: 'luc.moreau@petit-associes.test')` ; `app(AnnuaireDeLOrdre::class)` ; `$this->verifierLOrdre($cabinet, $this->proprietaireDuCabinet($cabinet))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
6. $this->assertSame([$sirenCorrect, false], [$cabinet->fresh()->siren, $cabinet->fresh()->estUnCabinetVerifie()])
7. $this->assertSame(EtatDuLien::Declare, $this->declaration($declarante->societe)->etat)
8. $this->assertTrue($cabinet->fresh()->estUnCabinetVerifie())
9. $this->assertSame([EtatDuLien::Actif, $cabinet->id], [$this->declaration($declarante->societe)->etat, $this->declaration($declarante->societe)->cabinet_id])
10. $this->assertSame(EtatDuLien::Actif, $lien->fresh()->etat)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
