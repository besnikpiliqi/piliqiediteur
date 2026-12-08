# `tests/Feature/Charges/CreditDeTvaTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (12)
- **Objet** : Charges et TVA de la société.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 109 ; sorts : adapter 12

## `test_le_proprietaire_sans_comptable_indique_un_credit_non_verifie_qui_passe_a_verifier_quand_un_comptable_arrive`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `lierLeCabinet()`, `ouvrirUnCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaire, '2026-11', -125000)` ; `app(CreditsDeTva::class)` ; `$this->lierLeCabinet($this->ouvrirUnCabinet(), $this->magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([-125000, 125000, '2026-11', ValideePar::Proprietaire, false], [$credit->solde, $credit->credit(), $credit->periode, $credit->saisi_comme, $credit->estVerifie()])
3. $this->assertSame(EtatDuCreditDeTva::NonVerifie, app(CreditsDeTva::class)->etat($this->societe, $credit))
4. $this->assertTrue(app(CreditsDeTva::class)->ancre($this->societe)?->is($credit))
5. $this->assertCount(1, $entrees)
6. $this->assertSame(CategorieAudit::Operations, $entrees[0]->categorie)
7. $this->assertNull($entrees[0]->anciennes_valeurs)
8. $this->assertSame(self::trie(['credit' => (string) $credit->uuid, 'periode' => '2026-11', 'cadence' => 'mensuelle', 'solde' => -125000, 'verifie' => false, 'verifie_par' => null, 'motif' => null]), self::trie($entrees[0]->nouvelles_valeurs))
9. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
10. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
11. $this->assertSame(EtatDuCreditDeTva::AVerifier, app(CreditsDeTva::class)->etat($this->societe, $credit->fresh()))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_solde_positif_est_refuse_avec_son_message`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaire, '2026-11', 10000)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-11', 10000), LogicException::class, DeclarerUnCreditDeTvaAction::REFUS_POSITIF)
3. $this->assertSame('Une TVA à payer de votre déclaration a été payée avec elle : elle ne se reporte pas. Saisissez votre crédit en négatif, ou 0 € si vous n\'en avez pas.', DeclarerUnCreditDeTvaAction::REFUS_POSITIF)
4. $this->assertSame(0, CreditDeTva::query()->withoutGlobalScope(SocieteScope::class)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_credit_se_declare_a_zero_euro`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaire, '2026-11', 0)` ; `app(CreditsDeTva::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([0, 0], [$credit->solde, $credit->credit()])
3. $this->assertTrue(app(CreditsDeTva::class)->ancre($this->societe)?->is($credit))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_periode_d_avant_l_arrivee_pas_encore_terminee_ou_deja_indiquee_est_refusee`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaire, '2026-10', -1000)` ; `$this->declarer($this->proprietaire, '2026-12', -1000)` ; `$this->declarer($this->proprietaire, '2026-13', -1000)` ; `$this->declarer($this->proprietaire, '2026-11', -1000)` ; `$this->declarer($this->proprietaire, '2026-11', -2000)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['2026-11'], CreditsDeTva::periodesDeclarables($this->societe, CadenceDeLaTva::Mensuelle, '2026-12-15'))
3. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-10', -1000), LogicException::class, 'PILIQI ne compte pas cette période, d\'avant votre arrivée : déclarez le crédit du mois de votre arrivée (novembre 2026) ou d\'un mois suivant.')
4. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-12', -1000), LogicException::class, 'Ce mois n\'est pas encore terminé : sa déclaration se dépose après sa fin, et son crédit se déclare à partir du 01/01/2027.')
5. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-13', -1000), LogicException::class, 'Cette période ne se déclare pas : choisissez un mois de la liste.')
6. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-11', -2000), LogicException::class, DeclarerUnCreditDeTvaAction::REFUS_DEJA_DECLAREE)
7. $this->assertSame(1, CreditDeTva::query()->withoutGlobalScope(SocieteScope::class)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cabinet_confirme_ou_corrige_avec_un_motif_et_le_proprietaire_qui_change_le_repasse_a_verifier`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->magasin)` ; `$this->declarer($this->proprietaire, '2026-11', -125000)` ; `app(ConfirmerUnCreditDeTvaAction::class)` ; `->handle($collaborateur, $this->societe, (string) $credit->uuid)` ; `app(CreditsDeTva::class)` ; `app(CorrigerUnCreditDeTvaAction::class)` ; `->handle($proprietaireDuCabinet, $this->societe, (string) $credit->uuid, -120000, ' ')` ; `->handle($proprietaireDuCabinet, $this->societe, (string) $credit->uuid, 500, 'Signe')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (21) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([ValideePar::Cabinet, (int) $collaborateur->id], [$confirme->verifie_comme, $confirme->verifie_par])
5. $this->assertSame('Paul Lefèvre (cabinet '.$cabinet->raison_sociale.')', $confirme->verifie_par_nom, 'Le nom figé du collaborateur nomme son cabinet.')
6. $this->assertSame(EtatDuCreditDeTva::Verifie, app(CreditsDeTva::class)->etat($this->societe, $confirme))
7. $this->assertThrows(fn () => $this->geste(fn () => app(ConfirmerUnCreditDeTvaAction::class)->handle($collaborateur, $this->societe, (string) $credit->uuid)), LogicException::class, ConfirmerUnCreditDeTvaAction::REFUS_DEJA_VERIFIE)
8. $this->assertThrows(fn () => $this->geste(fn () => app(CorrigerUnCreditDeTvaAction::class)->handle($proprietaireDuCabinet, $this->societe, (string) $credit->uuid, -120000, ' ')), LogicException::class, CorrigerUnCreditDeTvaAction::REFUS_SANS_MOTIF)
9. $this->assertThrows(fn () => $this->geste(fn () => app(CorrigerUnCreditDeTvaAction::class)->handle($proprietaireDuCabinet, $this->societe, (string) $credit->uuid, 500, 'Signe')), LogicException::class, DeclarerUnCreditDeTvaAction::REFUS_POSITIF)
10. $this->assertSame([-120000, 'Ligne 27 de la CA3 de novembre', ValideePar::Cabinet, true], [$corrige->solde, $corrige->motif, $corrige->verifie_comme, $corrige->estVerifie()])
11. $this->assertCount(1, $correction)
12. $this->assertSame([-125000, true, 'cabinet', null], [$correction[0]->anciennes_valeurs['solde'], $correction[0]->anciennes_valeurs['verifie'], $correction[0]->anciennes_valeurs['verifie_par'], $correction[0]->anciennes_valeurs['motif']])
13. $this->assertSame([-120000, true, 'cabinet', 'Ligne 27 de la CA3 de novembre'], [$correction[0]->nouvelles_valeurs['solde'], $correction[0]->nouvelles_valeurs['verifie'], $correction[0]->nouvelles_valeurs['verifie_par'], $correction[0]->nouvelles_valeurs['motif']])
14. $this->assertThrows(fn () => $this->geste(fn () => app(ModifierUnCreditDeTvaAction::class)->handle($proprietaireDuCabinet, $this->societe, (string) $credit->uuid, -110000)), AuthorizationException::class, ModifierUnCreditDeTvaAction::REFUS_DROIT)
15. $this->assertThrows(fn () => $this->geste(fn () => app(CorrigerUnCreditDeTvaAction::class)->handle($this->proprietaire, $this->societe, (string) $credit->uuid, -110000, 'Erreur')), AuthorizationException::class, CorrigerUnCreditDeTvaAction::REFUS_DROIT)
16. $this->assertSame([-110000, null, null, null], [$modifie->solde, $modifie->verifie_le, $modifie->verifie_comme, $modifie->motif])
17. $this->assertSame(EtatDuCreditDeTva::AVerifier, app(CreditsDeTva::class)->etat($this->societe, $modifie))
18. $this->assertSame(self::trie(['verifie' => true, 'solde' => -120000]), self::trie(array_intersect_key($this->entreesDAudit($this->societe, ActionAuditee::CreditDeTvaModifie)[0]->anciennes_valeurs ?? [], ['verifie' => 0, 'solde' => 0])))
19. $this->assertCount(1, $this->entreesDAudit($this->societe, ActionAuditee::CreditDeTvaConfirme))
20. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
21. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_saisi_par_l_expert_comptable_declare_nait_verifie`

- **Ligne** : 182
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($expert, '2026-11', -48000)` ; `app(CreditsDeTva::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([ValideePar::ExpertComptable, ValideePar::ExpertComptable, true], [$credit->saisi_comme, $credit->verifie_comme, $credit->estVerifie()])
3. $this->assertSame(EtatDuCreditDeTva::Verifie, app(CreditsDeTva::class)->etat($this->societe, $credit))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ni_un_administrateur_ni_un_responsable_ni_un_vendeur_ni_un_observateur_ne_touchent_au_credit`

- **Ligne** : 197
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `responsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaire, '2026-11', -125000)` ; `$this->declarer($compte, '2026-11', -1000)` ; `app(ModifierUnCreditDeTvaAction::class)` ; `->handle($compte, $this->societe, (string) $credit->uuid, -1000)` ; `app(ConfirmerUnCreditDeTvaAction::class)` ; `->handle($compte, $this->societe, (string) $credit->uuid)` ; `app(CorrigerUnCreditDeTvaAction::class)` ; `->handle($compte, $this->societe, (string) $credit->uuid, -1000, 'Motif')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->declarer($compte, '2026-11', -1000), AuthorizationException::class, GestesSurLeCreditDeTva::REFUS)
3. $this->assertThrows(fn () => $this->geste(fn () => app(ModifierUnCreditDeTvaAction::class)->handle($compte, $this->societe, (string) $credit->uuid, -1000)), AuthorizationException::class, GestesSurLeCreditDeTva::REFUS)
4. $this->assertThrows(fn () => $this->geste(fn () => app(ConfirmerUnCreditDeTvaAction::class)->handle($compte, $this->societe, (string) $credit->uuid)), AuthorizationException::class, GestesSurLeCreditDeTva::REFUS)
5. $this->assertThrows(fn () => $this->geste(fn () => app(CorrigerUnCreditDeTvaAction::class)->handle($compte, $this->societe, (string) $credit->uuid, -1000, 'Motif')), AuthorizationException::class, GestesSurLeCreditDeTva::REFUS)
6. $this->assertSame([-125000, null], [$credit->fresh()->solde, $credit->fresh()->verifie_le])
7. $this->assertSame(1, CreditDeTva::query()->withoutGlobalScope(SocieteScope::class)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_repetee_rend_le_credit_deja_enregistre_sans_doublon`

- **Ligne** : 223
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaire, '2026-11', -125000, $jeton)` ; `$this->declarer($this->proprietaire, '2026-11', -99000, $jeton)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($premier->is($repete))
3. $this->assertSame(1, CreditDeTva::query()->withoutGlobalScope(SocieteScope::class)->count())
4. $this->assertCount(1, $this->entreesDAudit($this->societe, ActionAuditee::CreditDeTvaDeclare))
5. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-11', -99000, $jeton), LogicException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_une_autre_societe_ne_se_lit_ni_ne_se_change`

- **Ligne** : 241
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaire, '2026-11', -125000)` ; `app(TenantContext::class)` ; `app(ModifierUnCreditDeTvaAction::class)` ; `->handle($autreProprietaire, $autreSociete, (string) $credit->uuid, -1000)` ; `->handle($autreProprietaire, $this->societe, (string) $credit->uuid, -1000)` ; `app(CreditsDeTva::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $this->geste(fn () => app(ModifierUnCreditDeTvaAction::class)->handle($autreProprietaire, $autreSociete, (string) $credit->uuid, -1000)), LogicException::class, GestesSurLeCreditDeTva::CREDIT_INTROUVABLE)
4. $this->assertThrows(fn () => $this->geste(fn () => app(ModifierUnCreditDeTvaAction::class)->handle($autreProprietaire, $this->societe, (string) $credit->uuid, -1000)), AuthorizationException::class, GestesSurLeCreditDeTva::REFUS)
5. $this->assertSame([], app(CreditsDeTva::class)->declarations($autreSociete)->all())
6. $this->assertNull(app(CreditsDeTva::class)->ancre($autreSociete))
7. $this->assertSame(-125000, $credit->fresh()->solde)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_hors_du_reel_normal_ou_dans_une_societe_revoquee_rien_ne_se_declare`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('societes')` ; `$this->declarer($this->proprietaire, '2026-11', -1000)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-11', -1000), LogicException::class, GestesSurLeCreditDeTva::REFUS_REGIME)
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::revoquerLaSociete() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-11', -1000), LogicException::class, GestesSurLeCreditDeTva::REFUS_SOCIETE)
5. $this->assertSame(0, CreditDeTva::query()->withoutGlobalScope(SocieteScope::class)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_membre_d_un_assujetti_unique_n_a_pas_de_credit_de_tva`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('societes')` ; `$this->declarer($this->proprietaire, '2026-11', -125000)` ; `DB::table('credits_de_tva')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse(CreditsDeTva::aLieuDansLa($membre))
3. $this->assertNull($messages->message($membre, $this->proprietaire, false, '#credit-de-tva', fn (): LectureDeLaTva => LectureDeLaTva::AvecLeReport))
4. $this->assertSame([], $messages->etape($this->proprietaire, $membre, '#credit-de-tva'))
5. $this->assertSame([], $messages->chosesAFaire($this->proprietaire, $membre, '#credit-de-tva'))
6. $this->assertThrows(fn () => $this->declarer($this->proprietaire, '2026-11', -125000), LogicException::class, GestesSurLeCreditDeTva::REFUS_ASSUJETTI_UNIQUE)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('credits_de_tva')->insert([...$ligne, 'uuid' => (string) Str::uuid(), 'periode' => '2026-12'])), QueryException::class, GardesDesCreditsDeTva::REFUS_SOCIETE)
8. $this->assertSame(1, CreditDeTva::query()->withoutGlobalScope(SocieteScope::class)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_garde_chaque_declaration`

- **Ligne** : 310
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-12-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaire, '2026-11', -125000)` ; `DB::table('credits_de_tva')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('credits_de_tva')->where('id', $credit->id)->delete()), QueryException::class)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('credits_de_tva')->where('id', $credit->id)->update(['periode' => '2026-12'])), QueryException::class, GardesDesCreditsDeTva::REFUS_FIGEE)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('credits_de_tva')->where('id', $credit->id)->update(['solde' => 100])), QueryException::class)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('credits_de_tva')->insert([...$ligne, 'uuid' => (string) Str::uuid(), 'periode' => '2026-10', 'cadence' => 'trimestrielle'])), QueryException::class, GardesDesCreditsDeTva::REFUS_SOCIETE)
6. $this->assertSame([-125000, '2026-11'], [$credit->fresh()->solde, $credit->fresh()->periode])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
