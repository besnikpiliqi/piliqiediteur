# `tests/Feature/Authorization/GardesDesTypesDActiviteTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (5)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 34 ; sorts : adapter 4, retirer 1

## `test_les_migrations_posent_chaque_garde_telle_que_poser_l_ecrit`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_garde_identifiants`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame($reposees, $this->gardesDesMigrations)
2. $this->assertNotContains([], array_column($reposees, 'declencheurs'))
3. $this->assertNotContains(null, array_column($reposees, 'fonction'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_type_inconnu_et_toute_modification_du_type`

- **Ligne** : 108
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_activite_et_nomenclature`
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Societe` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('societes')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('societes')->where('id', $societe->id)->update(['type_activite' => $vers->value])), QueryException::class, GardesDesTypesDActivite::TYPE_FIXE.' : le type d\'activité d\'une société ne change jamais')
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('societes')->where('id', $societe->id)->update(['type_activite' => 'boulangerie'])), QueryException::class, $inconnu)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('societes')->insert(['uuid' => (string) Str::uuid(), 'siren' => SocieteFactory::sirenFictif(), 'type_activite' => 'boulangerie'])), QueryException::class, $inconnu)
4. $this->assertSame($de->value, DB::table('societes')->where('id', $societe->id)->value('type_activite'))
5. $this->assertSame(1, DB::table('societes')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_magasin_dans_un_cabinet`

- **Ligne** : 126
- **Sort** : retirer
- **Module** : 1
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('magasins')`.
- **Raison du retrait** : le test vérifie qu'un cabinet d'expertise comptable n'a jamais de magasin : un cabinet a désormais ses propres établissements (`CLAUDE.md`, « Produit » (« qui a, comme toute société, au moins un établissement, où il facture ses honoraires ») ; `cabinets.md`).
- **Ce que les assertions deviennent** : un cabinet crée son établissement comme toute société (module 1, `Feature/Tenancy/CreerUnEtablissementTest`, variante du cabinet) ; la base n'a plus de garde qui refuse un établissement dans un cabinet.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins')->insert([...$copie, 'uuid' => (string) Str::uuid(), 'code' => 'CAB', 'societe_id' => $cabinet->id])), QueryException::class, $refus)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins')->where('id', $ailleurs->id)->update(['societe_id' => $cabinet->id])), QueryException::class, $refus)
6. $this->assertSame(0, DB::table('magasins')->where('societe_id', $cabinet->id)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_case_d_articles_dans_une_societe_sans_articles`

- **Ligne** : 144
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AutorisationAffectationTest` · `test_autorisations_d_articles_seulement_avec_des_articles`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('autorisations_affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_affectations')->insert(['affectation_id' => $affectation->id, 'autorisation' => PermissionRegistry::PRODUIT_VIEW])), QueryException::class, $refus)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_affectations')->where('affectation_id', $affectation->id)->where('autorisation', PermissionRegistry::FACTURE_VIEW)->update(['autorisation' => PermissionRegistry::PRODUIT_CREATE])), QueryException::class, $refus)
4. $this->assertEqualsCanonicalizing([PermissionRegistry::AVOIR_VIEW, PermissionRegistry::FACTURE_VIEW], $affectation->autorisations())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_produit_facture_d_achat_avoir_fournisseur_et_inventaire_sans_articles`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/AutorisationAffectationTest` · `test_autorisations_d_articles_seulement_avec_des_articles`
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Produit`, `FactureAchat`, `AvoirFournisseur`, `InventaireOuverture` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `app(TenantContext::class)` ; `->set($commerce)` ; `DB::table($table)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table($table)->insert([...$copie, 'magasin_id' => $services->id])), QueryException::class, $refus)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table($table)->where('id', $ligne->getKey())->update(['magasin_id' => $services->id])), QueryException::class, $refus)
5. $this->assertSame(0, DB::table($table)->where('magasin_id', $services->id)->count())
6. $this->assertSame((int) $commerce->id, (int) DB::table($table)->where('id', $ligne->getKey())->value('magasin_id'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
