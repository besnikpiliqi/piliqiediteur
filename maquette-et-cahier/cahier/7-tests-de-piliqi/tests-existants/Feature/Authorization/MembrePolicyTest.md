# `tests/Feature/Authorization/MembrePolicyTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (6)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 58 ; sorts : adapter 6

## `test_le_proprietaire_voit_et_gere_tous_les_comptes_sauf_le_sien`

- **Ligne** : 24
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_cases_d_un_responsable_cochees_par_le_proprietaire_seul`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `responsable()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($proprietaire->can('viewAny', User::class))
3. $this->assertTrue($proprietaire->can('create', User::class))
4. $this->assertTrue($proprietaire->can('view', $compte), $compte->name)
5. $this->assertTrue($proprietaire->can('update', $compte), $compte->name)
6. $this->assertTrue($proprietaire->can('suspendreOuReactiver', $compte), $compte->name)
7. $this->assertTrue($proprietaire->can('retirerDeLaSociete', $compte), $compte->name)
8. $this->assertTrue($proprietaire->can('redonnerLAcces', $compte), $compte->name)
9. $this->assertFalse($proprietaire->can('delete', $compte), $compte->name)
10. $this->assertTrue($proprietaire->can('view', $proprietaire))
11. $this->assertFalse($proprietaire->can($geste, $proprietaire), $geste)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_ne_voit_que_les_responsables_de_sa_portee`

- **Ligne** : 62
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_seul_le_proprietaire_change_un_responsable_ou_un_administrateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `responsable()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($autorise->can('viewAny', User::class))
3. $this->assertTrue($autorise->can('create', User::class))
4. $this->assertTrue($autorise->can('view', $responsable))
5. $this->assertTrue($autorise->can('update', $responsable))
6. $this->assertTrue($autorise->can('retirerDeLaSociete', $responsable))
7. $this->assertFalse($autorise->can('suspendreOuReactiver', $responsable))
8. $this->assertFalse($autorise->can('view', $compte), $compte->name)
9. $this->assertFalse($autorise->can('update', $compte), $compte->name)
10. $this->assertFalse($sansAutorisation->can('viewAny', User::class))
11. $this->assertFalse($sansAutorisation->can('create', User::class))
12. $this->assertFalse($sansAutorisation->can('view', $responsable))
13. $this->assertFalse($sansAutorisation->can('view', $responsableAilleurs))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_qui_redonne_l_acces_d_un_vendeur_ne_gere_pas_son_compte`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_vendeur_ne_devient_pas_administrateur_dans_un_etablissement_ferme`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([true, true, false], [$administrateur->can('view', $vendeur), $administrateur->can('redonnerLAcces', $vendeur), $administrateur->can('update', $vendeur)])
3. $this->assertTrue($administrateur->can('update', $responsable))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ne_voit_ni_ne_gere_un_compte_d_une_autre_societe`

- **Ligne** : 120
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_personne_qui_rejoint_une_autre_societe_recoit_un_nouveau_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaire->can($geste, $vendeurDAilleurs), $geste)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_cree_et_gere_les_administrateurs`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_seul_le_proprietaire_change_un_responsable_ou_un_administrateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($proprietaire->can('creerUnAdministrateur', User::class))
3. $this->assertTrue($proprietaire->can('modifierUnAdministrateur', $autreAdministrateur))
4. $this->assertTrue($proprietaire->can('transmettreLaPropriete', $autreAdministrateur))
5. $this->assertFalse($compte->can('creerUnAdministrateur', User::class), $compte->name)
6. $this->assertFalse($compte->can('modifierUnAdministrateur', $autreAdministrateur), $compte->name)
7. $this->assertFalse($compte->can('suspendreOuReactiver', $autreAdministrateur), $compte->name)
8. $this->assertFalse($compte->can('transmettreLaPropriete', $autreAdministrateur), $compte->name)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_du_cabinet_voit_et_gere_ses_collaborateurs`

- **Ligne** : 168
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_seul_le_proprietaire_change_un_responsable_ou_un_administrateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertTrue($proprietaireDuCabinet->can('creerUnCollaborateur', User::class))
5. $this->assertFalse($proprietaireDuCabinet->can('creerUnAdministrateur', User::class))
6. $this->assertTrue($proprietaireDuCabinet->can($geste, $collaborateur), $geste)
7. $this->assertFalse($compte->can('creerUnCollaborateur', User::class), $compte->name)
8. $this->assertFalse($compte->can($geste, $collaborateur), "{$compte->name} : {$geste}")
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
