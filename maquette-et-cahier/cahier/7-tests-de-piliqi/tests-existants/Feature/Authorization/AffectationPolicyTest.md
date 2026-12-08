# `tests/Feature/Authorization/AffectationPolicyTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 32 ; sorts : adapter 3

## `test_seuls_le_proprietaire_et_un_responsable_du_magasin_actif_gerent_ses_affectations`

- **Ligne** : 27
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($gestionnaire->can('viewAny', Affectation::class), $gestionnaire->name)
3. $this->assertTrue($gestionnaire->can('create', Affectation::class), $gestionnaire->name)
4. $this->assertTrue($gestionnaire->can('view', $affectation), $gestionnaire->name)
5. $this->assertTrue($gestionnaire->can('update', $affectation), $gestionnaire->name)
6. $this->assertTrue($gestionnaire->can('delete', $affectation), $gestionnaire->name)
7. $this->assertFalse($gestionnaire->can('forceDelete', $affectation), $gestionnaire->name)
8. $this->assertFalse($responsable->can('update', $saPropreAffectation))
9. $this->assertFalse($responsable->can('delete', $saPropreAffectation))
10. $this->assertTrue($proprietaire->can('update', $saPropreAffectation))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_affectation_d_un_autre_magasin_n_est_jamais_accessible`

- **Ligne** : 54
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_tous_les_etablissements_en_une_affectation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `->set($autre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse($compte->can('view', $vendeurDeLAutre), $compte->name)
4. $this->assertFalse($compte->can('update', $vendeurDeLAutre), $compte->name)
5. $this->assertFalse($compte->can('delete', $vendeurDeLAutre), $compte->name)
6. $this->assertFalse($responsable->can('viewAny', Affectation::class))
7. $this->assertFalse($responsable->can('view', $vendeurDeLAutre))
8. $this->assertFalse($proprietaireDUneAutreSociete->can('view', $vendeurDeLAutre))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ou_un_administrateur_ne_voit_aucune_affectation_du_magasin`

- **Ligne** : 82
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `administrateur()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($compte->can('viewAny', Affectation::class), $compte->name)
5. $this->assertFalse($compte->can('view', $vendeur), $compte->name)
6. $this->assertFalse($compte->can('create', Affectation::class), $compte->name)
7. ->assertForbidden()
8. ->assertForbidden()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
