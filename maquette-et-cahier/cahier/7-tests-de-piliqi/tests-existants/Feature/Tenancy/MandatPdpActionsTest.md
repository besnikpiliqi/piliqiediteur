# `tests/Feature/Tenancy/MandatPdpActionsTest.php`

- **Sort du fichier** : adapter
- **Module** : 9 (3)
- **Objet** : Mandat donné à la plateforme de facturation électronique.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 17 ; sorts : adapter 3

## `test_creer_un_mandat_enregistre_la_preuve_de_consentement_et_lactive_via_la_gateway`

- **Ligne** : 24
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : fabriques : `Magasin`, `User` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMandatPdpAction::class)` ; `->handle($magasin, $proprietaire)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(StatutMandatPdp::Active, $mandat->statut)
2. $this->assertNotNull($mandat->mandat_externe_id)
3. $this->assertNotNull($mandat->consentement_a)
4. $this->assertSame($proprietaire->id, $mandat->accorde_par)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_revoquer_un_mandat_change_son_statut_et_horodate_la_revocation`

- **Ligne** : 37
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : fabriques : `Magasin`, `User` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMandatPdpAction::class)` ; `->handle($magasin, $proprietaire)` ; `app(RevokerMandatPdpAction::class)` ; `->handle($mandat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(StatutMandatPdp::Revoque, $mandat->statut)
2. $this->assertNotNull($mandat->revoque_a)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_preuve_du_consentement_survit_a_une_panne_de_la_plateforme`

- **Ligne** : 55
- **Sort** : adapter
- **Module** : 9
- **Clé** : à reprendre par le module 9
- **Données de départ** : fabriques : `Magasin` ; aides : `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMandatPdpAction::class)` ; `->handle($magasin, $proprietaire)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => app(CreerMandatPdpAction::class)->handle($magasin, $proprietaire), ConnectionException::class)
2. $this->assertSame(StatutMandatPdp::EnAttente, $mandat->statut)
3. $this->assertSame($proprietaire->id, $mandat->accorde_par)
4. $this->assertTrue($mandat->consentement_a?->equalTo(self::aParis('2026-10-09 10:00')))
5. $this->assertNull($mandat->mandat_externe_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
