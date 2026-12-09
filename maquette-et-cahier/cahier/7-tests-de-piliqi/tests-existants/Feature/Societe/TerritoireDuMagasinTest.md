# `tests/Feature/Societe/TerritoireDuMagasinTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (21)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 21 ; **assertions** (développées dans les aides) : 273 ; sorts : adapter 21

## `test_la_creation_fixe_le_territoire_lu_a_la_commune_de_l_etablissement`

- **Ligne** : 87
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`.
- **Geste** : `Livewire::test(ModifierMagasin::class, ['record' => $magasin->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame([Territoire::Martinique, TerritoireTva::AntillesReunion, '8.50'], [$magasin->territoire, $magasin->territoireTva(), $magasin->tauxTvaParDefaut()])
4. $this->assertSame('martinique', $this->entreesDAudit($magasin->societe, ActionAuditee::MagasinCree)[0]->nouvelles_valeurs['territoire'])
5. ->assertSee('Martinique')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_etablissement_en_diffusion_partielle_prend_le_territoire_de_sa_commune`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_demenagement_dans_un_autre_territoire`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`.
- **Geste** : `$this->modifier($magasin, ['adresse' => '12 rue Victor Hugo', 'code_postal' => '97200', 'ville' => 'Fort-de-France'])` ; `$this->modifier($magasin, ['code_postal' => '75001', 'ville' => 'Paris'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le test modifie un établissement en diffusion partielle ; il est repris par l'entrée de la modification, `test_demenagement_dans_un_autre_territoire` (le code postal seul, dans un autre territoire que la commune, est refusé et le territoire reste celui de la commune ; dans le même territoire, il est gardé). La ville n'est plus envoyée : la commune et la ville sont celles du répertoire Sirene (`refus.etablissements.commune_du_repertoire` si elles le sont). Le refus du code postal 75001, `ModifierEtablissementAction::MESSAGE_TERRITOIRE_CHANGE`, devient `refus.etablissements.commune_et_code_postal` (« Le code postal n’est pas dans le même territoire que la commune de l’établissement au répertoire Sirene. ») ; l'établissement garde le code postal 97200 et le territoire `martinique` (`societe-et-etablissements.md`, diffusion partielle et territoire).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertSame([Territoire::Martinique, null, '8.50'], [$magasin->territoire, $magasin->code_postal, $magasin->tauxTvaParDefaut()])
4. $this->assertThrows(fn () => $this->modifier($magasin, ['code_postal' => '75001', 'ville' => 'Paris']), fn (ValidationException $refus): bool => $refus->errors() === ['code_postal' => [ModifierEtablissementAction::MESSAGE_TERRITOIRE_CHANGE]],)
5. $this->assertSame(['97200', Territoire::Martinique], [$magasin->fresh()->code_postal, $magasin->fresh()->territoire])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_etablissement_d_une_collectivite_d_outre_mer_est_refuse_par_sa_commune`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertThrows(fn () => $this->ouvrirUneSocieteSituee(['97133', 'SAINT-BARTHELEMY', '97701']), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [ControleSirene::MOTIF_TERRITOIRE_NON_GERE]],)
2. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
4. $this->assertSame(0, Magasin::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_etablissement_qu_aucune_commune_francaise_ne_situe_est_refuse`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUneSocieteSituee()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `app(TenantContext::class)` ; `app(ChangerSiretAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin, substr($aLEtranger, 9), self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Temporaire, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `app(RouvrirMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), self::MOT_DE_PASSE_DU_PROPRIETAIRE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
2. $this->assertThrows(fn () => $this->ouvrirUneSociete(['siren' => $siren, 'nic' => substr($siege, 9)]), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [ControleSirene::MOTIF_TERRITOIRE_INCONNU]],)
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
6. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
7. $this->assertThrows(fn () => app(ChangerSiretAction::class)->handle($this->proprietaireDe($magasin), $magasin, substr($aLEtranger, 9), self::MOT_DE_PASSE_DU_PROPRIETAIRE), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [ControleSirene::MOTIF_TERRITOIRE_INCONNU]],)
8. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
9. $this->assertThrows(fn () => app(RouvrirMagasinAction::class)->handle($this->proprietaireDe($magasin), $magasin->fresh(), self::MOT_DE_PASSE_DU_PROPRIETAIRE), LogicException::class, ControleSirene::MOTIF_TERRITOIRE_INCONNU,)
10. $this->assertSame([Territoire::Martinique, $magasin->siret, true], [$intact->territoire, $intact->siret, $intact->estFerme()])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_cree_quand_l_insee_ne_repond_pas_ne_numerote_rien`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `magasinCreePendantUnePanne()`, `validerUnAchat()`, `validerUnInventaireDOuverture()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->validerUnAchat()` ; `$this->validerUnInventaireDOuverture()` ; `Livewire::test(ModifierMagasin::class, ['record' => $magasin->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::magasinCreePendantUnePanne() → TerritoireDuMagasinTest::repertoire()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TerritoireDuMagasinTest::magasinCreePendantUnePanne() → TestCase::ouvrirUneSociete()
3. $this->assertNull($magasin->territoire)
4. $this->assertThrows(fn () => $this->validerUnAchat(), LogicException::class, Magasin::REFUS_TERRITOIRE_INCONNU)
5. $this->assertThrows(fn () => $this->validerUnInventaireDOuverture(), LogicException::class, Magasin::REFUS_TERRITOIRE_INCONNU)
6. $this->assertSame(0, SequenceDocument::query()->where('magasin_id', $magasin->id)->where('type_document', '!=', TypeDocument::Produit->value)->count())
7. ->assertSee('à fixer : établissement pas encore confirmé')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reprise_du_controle_fixe_le_territoire_et_l_inscrit_au_journal_des_evenements`

- **Ligne** : 195
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : aides : `magasinCreePendantUnePanne()`, `validerUnAchat()` ; horloge : `$this->travelTo(self::enUtc('2026-12-16 15:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`.
- **Geste** : `$this->artisan('app:reverifier-sirene')` ; `app(TenantContext::class)` ; `->set($confirme)` ; `$this->validerUnAchat()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::magasinCreePendantUnePanne() → TerritoireDuMagasinTest::repertoire()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TerritoireDuMagasinTest::magasinCreePendantUnePanne() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
5. ->assertSuccessful()
6. $this->assertSame([Territoire::Martinique, '97200'], [$confirme->territoire, $confirme->code_postal])
7. $this->assertNotNull($confirme->etablissement_verifie_le)
8. $this->assertSame([['parametre' => 'territoire', 'magasin' => ['id' => $magasin->id, 'nom' => 'Ma Boutique'], 'ancienne_valeur' => null, 'nouvelle_valeur' => 'martinique']], $this->changementsDeTerritoire($magasin))
9. $this->assertSame("FA-{$confirme->code}-2026-000001", $this->validerUnAchat()->numero)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reouverture_fixe_le_territoire_d_un_magasin_jamais_confirme`

- **Ligne** : 217
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `magasinCreePendantUnePanne()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`, `POINTE_A_PITRE`.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Temporaire, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `app(RouvrirMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), self::MOT_DE_PASSE_DU_PROPRIETAIRE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::magasinCreePendantUnePanne() → TerritoireDuMagasinTest::repertoire()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TerritoireDuMagasinTest::magasinCreePendantUnePanne() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
5. $this->assertSame(Territoire::Guadeloupe, $magasin->fresh()->territoire)
6. $this->assertSame([[null, 'guadeloupe']], array_map(fn (array $details): array => [$details['ancienne_valeur'], $details['nouvelle_valeur']], $this->changementsDeTerritoire($magasin)))
7. $this->assertSame([null, 'guadeloupe'], [$entree->anciennes_valeurs['territoire'], $entree->nouvelles_valeurs['territoire']])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouvel_etablissement_d_un_autre_territoire_est_refuse_meme_au_meme_taux`

- **Ligne** : 238
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `POINTE_A_PITRE`, `SAINT_DENIS_DE_LA_REUNION`, `FORT_DE_FRANCE`, `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `app(TenantContext::class)` ; `app(ChangerSiretAction::class)` ; `->handle($this->proprietaireDe($valide), $valide->fresh(), substr($siret, 9), self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `$this->modifier($aVerifier, ['nic' => substr($nic, 9)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
5. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
6. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
7. $this->assertThrows(fn () => app(ChangerSiretAction::class)->handle($this->proprietaireDe($valide), $valide->fresh(), substr($siret, 9), self::MOT_DE_PASSE_DU_PROPRIETAIRE), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [ChangerSiretAction::MESSAGE_TERRITOIRE_CHANGE]],)
8. $this->assertThrows(fn () => $this->modifier($aVerifier, ['nic' => substr($nic, 9)]), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [ChangerSiretAction::MESSAGE_TERRITOIRE_CHANGE]],)
9. $this->assertSame([Territoire::Guadeloupe, $valide->siret], [$valide->fresh()->territoire, $valide->fresh()->siret])
10. $this->assertSame([Territoire::Guadeloupe, $aVerifier->siret], [$aVerifier->fresh()->territoire, $aVerifier->fresh()->siret])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nic_corrige_pendant_une_panne_vers_un_autre_territoire_ne_se_confirme_pas_a_la_reprise`

- **Ligne** : 271
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `POINTE_A_PITRE`, `SAINT_DENIS_DE_LA_REUNION`.
- **Geste** : `$this->modifier($magasin, ['nic' => substr($aLaReunion, 9)])` ; `$this->artisan('app:reverifier-sirene')` ; `Livewire::test(VerificationSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. $this->assertSame([$aLaReunion, null], [$magasin->fresh()->siret, $magasin->fresh()->etablissement_verifie_le])
5. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
6. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
7. ->assertSuccessful()
8. $this->assertSame([Territoire::Guadeloupe, '97110', null], [$repris->territoire, $repris->code_postal, $repris->etablissement_verifie_le])
9. $this->assertSame(['negative', $aLaReunion], $this->controlesDeLEtablissement($magasin)[array_key_last($this->controlesDeLEtablissement($magasin))])
10. $this->assertSame("L'établissement de ce magasin (SIRET {$aLaReunion}) n'est pas encore confirmé par le répertoire Sirene de l'INSEE : aucune vente avant sa confirmation.", $repris->refusDeVente())
11. ->assertSee(ChangerSiretAction::MESSAGE_TERRITOIRE_CHANGE)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_livraison_dans_le_departement_d_un_magasin_sans_code_postal_reste_taxee`

- **Ligne** : 299
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_postal_de_5_chiffres`
- **Données de départ** : fabriques : `Client (professionnel)`, `Produit` ; aides : `ouvrirUneSocieteSituee()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `POINTE_A_PITRE`.
- **Geste** : `app(ControleNatureOperation::class)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]], [ 'nature_operation' => NatureOperation::LivraisonDom, 'livraiso…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertNull($magasin->code_postal)
4. $this->assertContains('la livraison reste dans le département d\'outre-mer du magasin', $livraison(self::FORT_DE_FRANCE))
5. $this->assertNotContains('la livraison reste dans le département d\'outre-mer du magasin', $livraison(self::POINTE_A_PITRE))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_d_un_autre_territoire_est_refusee_meme_au_meme_taux`

- **Ligne** : 327
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_champs_du_repertoire_refuses_de_l_ecran`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `POINTE_A_PITRE`.
- **Geste** : `$this->modifier($magasin, ['code_postal' => $codePostal])` ; `$this->modifier($magasin, ['code_postal' => null, 'pays' => 'BE', 'ville' => 'Bruxelles'])` ; `$this->modifier($magasin, ['adresse' => '3 rue Frébault', 'code_postal' => '97110'])` ; `$this->modifier($magasin, ['code_postal' => null])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $this->modifier($magasin, ['code_postal' => $codePostal]), fn (ValidationException $refus): bool => $refus->errors() === ['code_postal' => [ModifierEtablissementAction::MESSAGE_TERRITOIRE_CHANGE]],)
4. $this->assertThrows(fn () => $this->modifier($magasin, ['code_postal' => null, 'pays' => 'BE', 'ville' => 'Bruxelles']), fn (ValidationException $refus): bool => $refus->errors() === ['pays' => [ModifierEtablissementAction::MESSAGE_TERRITOIRE_CHANGE]],)
5. $this->assertSame(['FR', '97110', 'POINTE-A-PITRE'], [$magasin->fresh()->pays, $magasin->fresh()->code_postal, $magasin->fresh()->ville])
6. $this->assertSame(['3 rue Frébault', null, Territoire::Guadeloupe], [$magasin->fresh()->adresse, $magasin->fresh()->code_postal, $magasin->fresh()->territoire])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_et_le_modele_refusent_de_changer_un_territoire_fixe`

- **Ligne** : 357
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : fabriques : `Magasin (dansLeTerritoire)`, `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('magasins')` ; `app(TenantContext::class)` ; `app(DocumentNumberingService::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $enBase($magasin, null)), QueryException::class)
2. $this->assertThrows(fn () => app(TenantContext::class)->runAsSociete($magasin->societe, fn (): bool => $magasin->fresh()->forceFill(['territoire' => Territoire::Guadeloupe])->save()), LogicException::class, 'Le territoire d\'un magasin ne change plus une fois fixé')
3. $this->assertSame(1, $enBase($sansTerritoire, 'martinique'))
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $enBase($magasin, 'guadeloupe')), QueryException::class)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => $enBase($magasin, null)), QueryException::class)
6. $this->assertSame(1, $enBase($magasin, 'martinique'))
7. $this->assertSame([Territoire::Martinique, Territoire::Martinique], [$magasin->fresh()->territoire, $sansTerritoire->fresh()->territoire])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reverification_qui_lit_un_autre_territoire_alerte_sans_rien_changer`

- **Ligne** : 381
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_champs_du_repertoire_refuses_de_l_ecran`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `POINTE_A_PITRE`, `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->artisan('app:reverifier-sirene', ['--toutes' => true])` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Temporaire, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `app(RouvrirMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), self::MOT_DE_PASSE_DU_PROPRIETAIRE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. ->assertSuccessful()
5. $this->assertSame(Territoire::Martinique, $magasin->fresh()->territoire)
6. Mail::assertSent(AlerteEditeurMail::class, fn (AlerteEditeurMail $mail): bool => $mail->objet === 'Revérification Sirene : établissement situé dans un autre territoire')
7. $this->assertSame(['Territoire de votre magasin au répertoire Sirene', 'Écart au répertoire Sirene'], $this->titresDesAvis($magasin->societe))
8. $this->assertSame([Territoire::Martinique, false], [$magasin->fresh()->territoire, $magasin->fresh()->estFerme()])
9. $this->assertCount(2, Mail::sent(AlerteEditeurMail::class, fn (AlerteEditeurMail $mail): bool => $mail->objet === 'Revérification Sirene : établissement situé dans un autre territoire'))
10. $this->assertSame([], $this->changementsDeTerritoire($magasin))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_editeur_corrige_un_territoire_mal_lu_avant_le_premier_document_numerote_et_jamais_apres`

- **Ligne** : 411
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `validerUnAchat()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `POINTE_A_PITRE`, `SAINT_DENIS_DE_LA_REUNION`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `$this->validerUnAchat()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (19) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::corrigerLeTerritoire()
5. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::corrigerLeTerritoire()
6. ->expectsOutputToContain("Territoire du magasin {$magasin->code} corrigé : Guadeloupe.")
7. ->assertSuccessful()
8. $this->assertSame([Territoire::Guadeloupe, '8.50'], [$magasin->fresh()->territoire, $magasin->fresh()->tauxTvaParDefaut()])
9. $this->assertSame([['martinique', 'guadeloupe']], array_map(fn (array $details): array => [$details['ancienne_valeur'], $details['nouvelle_valeur']], $this->changementsDeTerritoire($magasin)))
10. $this->assertSame([['territoire' => 'martinique'], ['territoire' => 'guadeloupe'], 'editeur', null], [$entree->anciennes_valeurs, $entree->nouvelles_valeurs, $entree->origine, $entree->auteur_id])
11. $this->assertSame(['Territoire de votre magasin corrigé'], $this->titresDesAvis($magasin->societe))
12. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
13. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::corrigerLeTerritoire()
14. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::corrigerLeTerritoire()
15. ->expectsOutputToContain(CorrigerLeTerritoireAction::MESSAGE_DOCUMENT_NUMEROTE)
16. ->assertFailed()
17. $this->assertSame(Territoire::Guadeloupe, $magasin->fresh()->territoire)
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_alerte_d_un_territoire_lu_ailleurs_ne_propose_que_la_suite_possible`

- **Ligne** : 441
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `validerUnAchat()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `CAYENNE`, `POINTE_A_PITRE`.
- **Geste** : `$this->validerUnAchat()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. $this->assertSame([$ecart('en Guyane').' Le logiciel ne gère pas ce territoire : aucune correction n\'est possible, ni du territoire du magasin ni par un nouveau magasin sur cet établissement. Vos ventes continuent ; l\'éditeur, prévenu, pourra vous contacter.', 'Territoire que le logiciel ne gère pas : ni editeur:corriger-territoire ni editeur:liberer-siret ne s\'appliquent ; à vous de décider.',], $this->suiteDeLAlerteDuTerritoire($magasin))
5. ->assertSuccessful() ⟵ TerritoireDuMagasinTest::suiteDeLAlerteDuTerritoire()
6. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
7. $this->assertSame([$ecart('en Guadeloupe').' Le magasin n\'a numéroté aucun document : l\'éditeur peut corriger son territoire. Vos ventes continuent ; l\'éditeur, prévenu, pourra vous contacter.', 'Le magasin n\'a numéroté aucun document : corrigez son territoire (editeur:corriger-territoire).',], $this->suiteDeLAlerteDuTerritoire($magasin))
8. ->assertSuccessful() ⟵ TerritoireDuMagasinTest::suiteDeLAlerteDuTerritoire()
9. $this->assertSame([$ecart('en Guadeloupe').' Le magasin a déjà numéroté des documents : son territoire ne se corrige plus. Pour vendre sous le bon territoire, fermez ce magasin pour cessation ; l\'éditeur libérera alors son SIRET, et vous créerez un nouveau magasin sur cet établissement. Vos ventes continuent ; l\'éditeur, prévenu, pourra vous contacter.', 'Le magasin a déjà numéroté des documents : son territoire ne se corrige plus. Une fois le magasin fermé pour cessation par la société, libérez son SIRET (editeur:liberer-siret) pour un nouveau magasin sur cet établissement.',], $this->suiteDeLAlerteDuTerritoire($magasin))
10. ->assertSuccessful() ⟵ TerritoireDuMagasinTest::suiteDeLAlerteDuTerritoire()
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_un_document_numerote_le_siret_libere_par_l_editeur_sert_a_un_nouveau_magasin`

- **Ligne** : 481
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `validerUnAchat()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `POINTE_A_PITRE`, `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->validerUnAchat()` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Cessation, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `Livewire::test(CreerMagasin::class)` ; `->fillForm(['etablissement' => $magasin->siret, 'nom' => 'Boutique de Pointe-à-Pitre'])` ; `->call('create')` ; `Livewire::test(ModifierMagasin::class, ['record' => $magasin->getRouteKey()])` ; `app(RouvrirMagasinAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (39) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::corrigerLeTerritoire()
5. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::corrigerLeTerritoire()
6. ->expectsOutputToContain('La société ferme ce magasin pour cessation, puis l\'éditeur libère son SIRET (editeur:liberer-siret) pour un nouveau magasin sur le même établissement.')
7. ->assertFailed()
8. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
9. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
10. ->expectsOutputToContain(LibererLeSiretAction::MESSAGE_PAS_FERME_POUR_CESSATION)
11. ->assertFailed()
12. $this->assertThrows(fn () => $this->ouvrirUnAutreMagasin($magasin, ['nic' => substr((string) $magasin->siret, 9)]), ValidationException::class)
13. ->assertSeeText(CreerMagasin::MARQUE_DEJA_UN_MAGASIN)
14. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
15. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
16. ->expectsOutputToContain("SIRET {$magasin->siret} du magasin {$magasin->code} libéré : la société peut créer un nouveau magasin sur cet établissement, qui prendra son territoire (Guadeloupe).")
17. ->assertSuccessful()
18. ->assertDontSeeText(CreerMagasin::MARQUE_DEJA_UN_MAGASIN)
19. ->assertHasNoFormErrors()
20. $this->assertSame([$magasin->siret, Territoire::Guadeloupe, '8.50'], [$nouveau->siret, $nouveau->territoire, $nouveau->tauxTvaParDefaut()])
21. $this->assertNotSame($magasin->code, $nouveau->code)
22. $this->assertSame([[$magasin->id, true, LibererLeSiretAction::MOTIF_TERRITOIRE_MAL_LU], [$nouveau->id, false, null]], SiretMagasin::query()->where('siret', $magasin->siret)->orderBy('id')->get()->map(fn (SiretMagasin $reservation): array => [$reservation->magasin_id, $reservation->libere_le !== null, $reservation->motif_liberation])->all(),)
23. $this->assertSame([$magasin->siret, Territoire::Martinique, true, true], [$ancien->siret, $ancien->territoire, $ancien->aLibereSonSiret(), $ancien->estFermePourCessation()])
24. $this->assertSame([['concluante', $magasin->siret], ['concluante', $magasin->siret]], $this->controlesDeLEtablissement($magasin))
25. $this->assertSame([null, ['motif' => LibererLeSiretAction::MOTIF_TERRITOIRE_MAL_LU, 'siret' => $magasin->siret, 'territoire' => 'martinique', 'territoire_lu' => 'guadeloupe'], 'editeur', null, $magasin->id], [$entree->anciennes_valeurs, $entree->nouvelles_valeurs, $entree->origine, $entree->auteur_id, $entree->magasin_id],)
26. $this->assertContains('SIRET de votre magasin libéré', $this->titresDesAvis($magasin->societe))
27. ->assertSeeText('Fermé : cessation d\'activité ; SIRET libéré pour un nouveau magasin')
28. ->assertActionHidden('rouvrir')
29. ->assertActionHidden('changerLeSiret')
30. $this->assertThrows(fn () => app(RouvrirMagasinAction::class)->handle($this->proprietaireDe($magasin), $magasin->fresh(), self::MOT_DE_PASSE_DU_PROPRIETAIRE), LogicException::class, RouvrirMagasinAction::MESSAGE_SIRET_LIBERE)
31. $this->assertThrows(fn () => app(ChangerSiretAction::class)->handle($this->proprietaireDe($magasin), $magasin->fresh(), substr(IdentifiantsInsee::avecSaCle($magasin->societe->siren.'0007'), 9), self::MOT_DE_PASSE_DU_PROPRIETAIRE), LogicException::class, ChangerSiretAction::MESSAGE_SIRET_LIBERE)
32. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
33. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
34. ->expectsOutputToContain(LibererLeSiretAction::MESSAGE_DEJA_LIBERE)
35. ->assertFailed()
36. $this->assertSame([true, $magasin->siret], [$magasin->fresh()->estFermePourCessation(), $magasin->fresh()->siret])
37. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::SiretLibere))
38. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
39. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avant_la_validation_le_siret_libere_sert_aussi_a_un_nouveau_magasin`

- **Ligne** : 540
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `validerUnAchat()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `POINTE_A_PITRE`, `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->validerUnAchat()` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Cessation, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `$this->modifier($magasin, ['nic' => substr(IdentifiantsInsee::avecSaCle($magasin->societe->siren.'0007'), 9)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
5. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
6. ->assertSuccessful()
7. $this->assertThrows(fn () => $this->modifier($magasin, ['nic' => substr(IdentifiantsInsee::avecSaCle($magasin->societe->siren.'0007'), 9)]), LogicException::class, ModifierEtablissementAction::MESSAGE_SIRET_LIBERE)
8. $this->assertSame([$magasin->siret, Territoire::Guadeloupe], [$nouveau->siret, $nouveau->territoire])
9. $this->assertSame([$magasin->siret, true], [$magasin->fresh()->siret, $magasin->fresh()->aLibereSonSiret()])
10. $this->assertSame(0, SiretMagasin::query()->where('siret', $magasin->siret)->count())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liberation_du_siret_est_refusee_hors_de_son_cas_sans_rien_ecrire`

- **Ligne** : 564
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_hors_du_siren`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `validerUnAchat()`, `ouvrirUnAutreMagasinSitue()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `MOT_DE_PASSE_DU_PROPRIETAIRE`, `POINTE_A_PITRE`, `CAYENNE`.
- **Geste** : `$this->validerUnAchat()` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $sansDocument->fresh(), MotifFermeture::Cessation, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Temporaire, self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `app(RouvrirMagasinAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), self::MOT_DE_PASSE_DU_PROPRIETAIRE)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), MotifFermeture::Cessation, self::MOT_DE_PASSE_DU_PROPRIETAIRE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (42) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
5. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
6. ->expectsOutputToContain(LibererLeSiretAction::MESSAGE_AUCUN_DOCUMENT)
7. ->assertFailed()
8. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
9. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
10. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
11. ->expectsOutputToContain(LibererLeSiretAction::MESSAGE_AUCUN_DOCUMENT)
12. ->assertFailed()
13. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
14. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
15. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
16. ->expectsOutputToContain(LibererLeSiretAction::MESSAGE_PAS_FERME_POUR_CESSATION)
17. ->assertFailed()
18. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
19. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
20. ->expectsOutputToContain(LibererLeSiretAction::MESSAGE_PAS_FERME_POUR_CESSATION)
21. ->assertFailed()
22. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
23. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
24. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
25. ->expectsOutputToContain(LibererLeSiretAction::MESSAGE_MEME_TERRITOIRE)
26. ->assertFailed()
27. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
28. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
29. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
30. ->expectsOutputToContain(ControleSirene::MOTIF_TERRITOIRE_NON_GERE)
31. ->assertFailed()
32. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
33. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
34. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
35. ->expectsOutputToContain(LibererLeSiretAction::MESSAGE_REPERTOIRE_NE_CONFIRME_PAS)
36. ->assertFailed()
37. $this->assertSame([false, false], [$magasin->fresh()->aLibereSonSiret(), $sansDocument->fresh()->aLibereSonSiret()])
38. $this->assertSame(0, SiretMagasin::query()->whereIn('magasin_id', [$magasin->id, $sansDocument->id])->whereNotNull('libere_le')->count())
39. $this->assertSame($controles, $this->controlesDeLEtablissement($magasin))
40. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::SiretLibere))
41. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
42. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liberation_ne_designe_jamais_le_magasin_d_une_autre_societe`

- **Ligne** : 600
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : aides : `ouvrirUneSocieteSituee()`, `validerUnAchat()`, `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FORT_DE_FRANCE`, `POINTE_A_PITRE`, `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->validerUnAchat()` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($autre), $autre->fresh(), MotifFermeture::Cessation, self::MOT_DE_PASSE_DU_PROPRIETAIRE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::repertoireSireneFactice()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSocieteSituee() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TerritoireDuMagasinTest::repertoire()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. ->expectsQuestion('Nom de l\'opérateur', 'alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
6. ->expectsQuestion('Secret de l\'opérateur', 'secret-d-alice') ⟵ TerritoireDuMagasinTest::libererLeSiret()
7. ->expectsOutputToContain(ProcedureDeLEditeur::MESSAGE_MAGASIN_INTROUVABLE)
8. ->assertFailed()
9. $this->assertFalse($autre->fresh()->aLibereSonSiret())
10. $this->assertSame([], $this->entreesDAudit($autre->societe, ActionAuditee::SiretLibere))
11. $this->assertSame([], $this->entreesDAudit($societe, ActionAuditee::SiretLibere))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_et_le_modele_gardent_un_seul_magasin_par_siret_non_libere`

- **Ligne** : 625
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_inconnu_au_repertoire`
- **Données de départ** : fabriques : `Magasin (dansLeTerritoire)`, `Societe (avecProprietaire)` ; horloge : `$this->travelTo(self::enUtc('2026-11-02 10:00:00'))` ; `$this->travelTo(self::enUtc('2026-11-03 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('magasins')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($magasin->societe->estValidee())
2. $this->assertThrows($this->dansUnPointDeSauvegarde($memeSiret), QueryException::class)
3. $this->assertThrows(fn () => $liberer($magasin->fresh()), LogicException::class, 'Seul le SIRET d\'un magasin fermé pour cessation se libère')
4. $this->assertSame([$magasin->siret, false], [$nouveau->siret, $nouveau->aLibereSonSiret()])
5. $this->assertThrows($this->dansUnPointDeSauvegarde($memeSiret), QueryException::class)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('magasins')->where('id', $magasin->id)->update(['siret_libere_le' => null])), QueryException::class)
7. $this->assertThrows(fn () => $magasin->fresh()->forceFill(['statut' => StatutMagasin::Actif, 'motif_fermeture' => null])->save(), LogicException::class, 'Un magasin dont le SIRET a été libéré ne se rouvre jamais et garde son SIRET.')
8. $this->assertThrows(fn () => $liberer($magasin->fresh()), LogicException::class, 'Seul le SIRET d\'un magasin fermé pour cessation se libère')
9. $this->assertSame(self::enUtc('2026-11-02 10:00:00')->getTimestamp(), $magasin->fresh()->siret_libere_le->getTimestamp())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_verifie_a_toujours_un_territoire`

- **Ligne** : 652
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`
- **Données de départ** : fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => Magasin::factory()->create(['territoire' => null]), LogicException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
