# `tests/Feature/Societe/MagasinResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (41)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 41 ; **assertions** (développées dans les aides) : 303 ; sorts : adapter 39, garder 2

## `test_l_adresse_d_une_fiche_de_magasin_qui_ne_porte_pas_un_identifiant_repond_404`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(preg_replace('#/[^/]+$#', '/'.$cle, $adresse))` ; `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. ->assertOk()
5. ->assertSee('Lyon')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_ne_montre_que_les_magasins_de_la_portee`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMagasins::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$lyon, $villeurbanne])
4. ->assertCanNotSeeTableRecords([$ailleurs])
5. ->assertCanSeeTableRecords([$lyon])
6. ->assertCanNotSeeTableRecords([$villeurbanne, $ailleurs])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_etablissements_actifs_vient_du_repertoire_sirene`

- **Ligne** : 128
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $page->assertSet('listeDisponible', true)
2. ->assertSet('listeComplete', true)
3. ->assertSeeText(['SIRET '.$this->siege($societe).' (siège)', 'SIRET '.$this->boutique($societe).' · '.FauxRepertoireSirene::ENSEIGNE_DE_LA_BOUTIQUE, '1 RUE DE LA REPUBLIQUE, 75001 PARIS'])
4. ->assertDontSeeText(['FERME DEPUIS', $ferme])
5. $this->assertSame([$this->siege($societe), $this->boutique($societe)], array_map(strval(...), array_keys($page->get('etablissements'))))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_un_etablissement_preremplit_le_nic_le_nom_l_adresse_et_le_code`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_adresse_du_repertoire`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => $this->siege($societe)])` ; `->fillForm(['etablissement' => $this->boutique($societe)])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. ->assertFormSet(['nic' => substr($this->siege($societe), 9), 'nom' => 'Magasin Paris', 'code' => 'PARIS'])
2. ->assertSeeText('1 RUE DE LA REPUBLIQUE, 75001 PARIS')
3. ->assertFormSet(['nic' => substr($this->boutique($societe), 9), 'nom' => 'Boutique Republique', 'code' => 'PARIS'])
4. ->assertHasNoFormErrors()
5. $page->assertRedirect(MagasinResource::getUrl('index', panel: 'societe', tenant: $societe))
6. $this->assertSame(['Boutique Republique', 'PARIS', $this->boutique($societe), '1 RUE DE LA REPUBLIQUE', '75001', 'PARIS'], [$magasin->nom, $magasin->code, $magasin->siret, $magasin->adresse, $magasin->code_postal, $magasin->ville],)
7. $this->assertNotNull($magasin->etablissement_verifie_le)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_propose_est_unique_dans_la_societe_et_ignore_les_autres_societes`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_societe_id_code_unique`
- **Données de départ** : fabriques : `Magasin` ; aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => $this->siege($societe)])` ; `->call('create')` ; `->fillForm(['etablissement' => $this->boutique($societe)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertFormSet(['code' => 'PARIS'])
2. ->assertHasNoFormErrors()
3. ->assertFormSet(['code' => 'PARIS2'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_et_le_code_proposes_suivent_l_etablissement_sans_ecraser_une_saisie`

- **Ligne** : 196
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_forme`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => $this->boutique($societe)])` ; `->fillForm(['code' => 'lyon1'])` ; `->fillForm(['etablissement' => $this->siege($societe)])` ; `->fillForm(['nom' => 'Lyon Centre'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertFormSet(['nom' => 'Magasin Paris', 'code' => 'lyon1'])
2. ->assertFormSet(['nom' => 'Lyon Centre', 'code' => 'lyon1', 'nic' => substr($this->boutique($societe), 9)])
3. ->assertHasNoFormErrors()
4. $this->assertSame(['Lyon Centre', 'LYON1'], [Magasin::query()->sole()->nom, Magasin::query()->sole()->code])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_passer_a_la_saisie_du_nic_vide_le_nom_et_le_code_proposes_sans_toucher_une_saisie`

- **Ligne** : 221
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_postal_de_5_chiffres`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => $this->siege($societe)])` ; `->fillForm(['etablissement' => CreerMagasin::AUTRE_ETABLISSEMENT])` ; `->fillForm(['nom' => 'Lyon Centre'])` ; `->fillForm(['nic' => substr($lyon, 9)])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. ->assertFormSet(['nom' => 'Magasin Paris', 'code' => 'PARIS'])
2. ->assertFormSet(['nic' => null, 'nom' => null, 'code' => null])
3. ->assertFormSet(['nic' => null, 'nom' => 'Lyon Centre', 'code' => null])
4. ->assertHasNoFormErrors()
5. $this->assertSame(['Lyon Centre', 'LYONCE', $lyon, 'LYON'], [$magasin->nom, $magasin->code, $magasin->siret, $magasin->ville])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_mal_forme_est_refuse_sans_rien_creer`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_forme`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => $this->siege($societe), 'code' => 'LYON-1'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertHasFormErrors(['code' => fn (array $reglesEnEchec, array $messages): bool => $messages === [CodeMagasinLibre::MESSAGE]])
2. $this->assertSame(0, Magasin::query()->count())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_etablissement_deja_magasin_de_la_societe_est_marque_et_refuse`

- **Ligne** : 261
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_deja_dans_la_societe`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `->fillForm(['etablissement' => $this->siege($societe)])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertSeeText($this->siege($societe).' (siège)')
2. ->assertSeeText('1 RUE DE LA REPUBLIQUE, 75001 PARIS — '.CreerMagasin::MARQUE_DEJA_UN_MAGASIN)
3. ->assertHasFormErrors(['nic' => fn (array $reglesEnEchec, array $messages): bool => $messages === [SiretsDesMagasins::MESSAGE_SIRET_RESERVE]])
4. $this->assertSame(1, Magasin::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_saisie_du_nic_suit_les_memes_controles_et_refuse_un_etablissement_ferme_ou_d_une_autre_entreprise`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_ferme_en_lecture_seule`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => CreerMagasin::AUTRE_ETABLISSEMENT, 'nic' => (string) $nic, 'nom' => 'Autre'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertDontSeeText('RATTACHE AILLEURS')
2. ->assertHasFormErrors(['nic' => fn (array $reglesEnEchec, array $messages): bool => $messages === [$motif]])
3. $this->assertSame(0, Magasin::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_la_liste_du_repertoire_le_nic_se_saisit`

- **Ligne** : 313
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => CreerMagasin::AUTRE_ETABLISSEMENT, 'nic' => substr($this->boutique($societe), 9), 'nom' => 'Ma Boutique'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. ->assertSet('listeDisponible', false)
2. ->assertSet('etablissements', [])
3. ->assertSeeText(CreerMagasin::MESSAGE_LISTE_INDISPONIBLE)
4. ->assertHasNoFormErrors()
5. $this->assertSame($this->boutique($societe), Magasin::query()->sole()->siret)
6. $this->assertNotNull(Magasin::query()->sole()->etablissement_verifie_le)
7. ->assertSet('listeComplete', false)
8. ->assertSeeText(CreerMagasin::MESSAGE_LISTE_PARTIELLE)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_rouvrir_la_creation_ne_relit_pas_la_liste_qui_se_garde_pour_la_societe`

- **Ligne** : 340
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_premier_etablissement_principal_et_periode_si_la_societe_est_validee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `ouvrirLaCreation()`, `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSet('listeDisponible', true)
3. ->assertSet('listeDisponible', true)
4. ->assertSeeText($this->boutique($societe).' · '.FauxRepertoireSirene::ENSEIGNE_DE_LA_BOUTIQUE)
5. $this->assertSame(1, $repertoire->listes)
6. ->assertSet('listeDisponible', true)
7. $this->assertSame(2, $repertoire->listes)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_dela_de_la_limite_la_page_ne_consulte_plus_le_repertoire`

- **Ligne** : 363
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => CreerMagasin::AUTRE_ETABLISSEMENT, 'nic' => $nicACleInvalide, 'nom' => 'Ma Boutique'])` ; `->call('create')` ; `->fillForm(['etablissement' => CreerMagasin::AUTRE_ETABLISSEMENT, 'nic' => substr($this->boutique($societe), 9), 'nom' => 'Ma Boutique'])` ; `->fillForm(['etablissement' => $this->boutique($societe)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. ->assertSet('listeDisponible', false)
2. ->assertHasFormErrors(['nic' => fn (array $reglesEnEchec, array $messages): bool => $messages === [SiretValide::MESSAGE]])
3. ->assertHasFormErrors(['nic' => fn (array $reglesEnEchec, array $messages): bool => $messages === [CreerMagasin::MESSAGE_TROP_DE_CONSULTATIONS]])
4. ->assertSet('listeDisponible', false)
5. ->assertSeeText(CreerMagasin::MESSAGE_LISTE_INDISPONIBLE)
6. $this->assertSame([1, $etablissementsConsultes, 0], [$repertoire->listes, $repertoire->etablissements, Magasin::query()->count()])
7. ->assertSet('listeDisponible', true)
8. ->assertHasNoFormErrors()
9. $this->assertSame([2, $this->boutique($societe)], [$repertoire->listes, Magasin::query()->sole()->siret])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_information_sur_une_autre_societe_n_apparait_dans_la_liste_ni_dans_les_messages`

- **Ligne** : 405
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `TRACES_DE_L_AUTRE_SOCIETE`.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)` ; `->fillForm(['etablissement' => $this->boutique($societe)])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertDontSeeText(self::TRACES_DE_L_AUTRE_SOCIETE)
3. ->assertFormSet(['code' => 'PARIS'])
4. ->assertHasNoFormErrors()
5. ->assertDontSeeText(self::TRACES_DE_L_AUTRE_SOCIETE)
6. $this->assertSame($this->boutique($societe), Magasin::query()->where('societe_id', $societe->id)->sole()->siret)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_reserve_par_une_autre_societe_est_refuse_sans_rien_en_dire`

- **Ligne** : 431
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : fabriques : `Magasin (avecLaSociete)` ; aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `TRACES_DE_L_AUTRE_SOCIETE`.
- **Geste** : `->fillForm(['etablissement' => $this->boutique($societe)])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertDontSeeText(self::TRACES_DE_L_AUTRE_SOCIETE)
2. ->assertHasFormErrors(['nic' => fn (array $reglesEnEchec, array $messages): bool => $messages === [SiretsDesMagasins::MESSAGE_SIRET_RESERVE]])
3. ->assertDontSeeText(self::TRACES_DE_L_AUTRE_SOCIETE)
4. $this->assertSame(0, Magasin::query()->where('societe_id', $societe->id)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_etablissements_ne_se_modifie_pas_par_une_requete`

- **Ligne** : 453
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set('etablissements', [FauxRepertoireSirene::siretDuSiege(SocieteFactory::sirenFictif()) => ['nic' => '00011', 'enseigne' => null, 'adresse' => 'ai…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => $this->ouvrirLaCreation($societe)->set('etablissements', [FauxRepertoireSirene::siretDuSiege(SocieteFactory::sirenFictif()) => ['nic' => '00011', 'enseigne' => null, 'adresse' => 'ailleurs', 'ville' => 'AILLEURS', 'siege' => true, 'territoire_gere' => true]]), CannotUpdateLockedPropertyException::class,)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seuls_le_proprietaire_et_un_administrateur_de_tous_les_magasins_autorise_creent_un_magasin`

- **Ligne** : 469
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_seuls_le_proprietaire_et_un_administrateur_avec_l_acces_a_tous_creent`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMagasins::class)` ; `Livewire::test(CreerMagasin::class)` ; `->fillForm(['etablissement' => $this->boutique($societe)])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('create')
3. ->assertForbidden()
4. ->assertActionVisible('create')
5. ->assertHasNoFormErrors()
6. $this->assertSame(2, $societe->magasins()->count())
7. ->assertForbidden()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_creation_se_fait_par_le_nic_apres_le_siren_fixe`

- **Ligne** : 501
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_hors_du_siren`
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirLaCreation()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['etablissement' => CreerMagasin::AUTRE_ETABLISSEMENT, 'nic' => substr($this->boutique($societe), 9), 'nom' => 'Ma Boutique'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertSeeText("Les établissements actifs de votre SIREN {$societe->siren}")
2. ->assertFormFieldDoesNotExist('siren')
3. ->assertHasNoFormErrors()
4. $this->assertSame($societe->siren.substr($this->boutique($societe), 9), Magasin::query()->where('societe_id', $societe->id)->sole()->siret)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_magasin_reenregistre_son_propre_siret`

- **Ligne** : 518
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_siret_du_siren`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['nom' => 'Ma Boutique de Lyon', 'nic' => substr($magasin->siret, 9)])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(['Ma Boutique de Lyon', $magasin->siret], [$magasin->fresh()->nom, $magasin->fresh()->siret])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_enregistrer_la_page_d_un_magasin_revient_a_la_liste_des_magasins`

- **Ligne** : 535
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Etablissements/FicheDUnEtablissementTest` · `test_enregistrer_l_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['nom' => 'Ma Boutique de Lyon'])` ; `->call('save')` ; `->fillForm(['nom' => 'Lyon Centre'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertRedirect($liste)
4. ->assertHasNoFormErrors()
5. ->assertRedirect($liste)
6. $this->assertSame('Lyon Centre', $magasin->fresh()->nom)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_saisi_en_minuscules_s_enregistre_en_majuscules`

- **Ligne** : 547
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_forme`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['code' => 'lyon1'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('LYON1', $magasin->fresh()->code)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pays_saisi_en_minuscules_s_enregistre_en_majuscules`

- **Ligne** : 556
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_champs_du_repertoire_refuses_de_l_ecran`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['pays' => 'fr', 'code_postal' => '13002', 'ville' => 'Marseille'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(['FR', '13002'], [$magasin->fresh()->pays, $magasin->fresh()->code_postal])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_refuse_n_est_pas_enregistre`

- **Ligne** : 583
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_activite_et_nomenclature`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['code' => $code])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['code' => fn (array $reglesEnEchec, array $messages): bool => $messages === [$message]])
3. $this->assertSame('MABOUT', $magasin->fresh()->code)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_se_verrouille_au_premier_document_numerote`

- **Ligne** : 602
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_code_definitif_des_le_premier_document`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsDisabled('code')
3. ->assertSeeText('Il figure déjà dans les numéros des documents du magasin : il ne change plus.')
4. $this->assertThrows(fn () => $magasin->fresh()->update(['code' => 'AUTRE']), LogicException::class, 'Le code du magasin figure déjà dans les numéros de ses documents : il ne change plus.')
5. $this->assertSame('MABOUT', $magasin->fresh()->code)
6. $this->assertTrue($magasin->fresh()->aNumeroteUnDocument())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_premier_produit_ne_verrouille_pas_le_code`

- **Ligne** : 620
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_code_definitif_des_le_premier_document`
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['code' => 'LYON1'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsEnabled('code')
3. ->assertHasNoFormErrors()
4. $this->assertSame('LYON1', $magasin->fresh()->code)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_devenu_definitif_pendant_la_saisie_n_est_pas_enregistre`

- **Ligne** : 635
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_postal_de_5_chiffres`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['code' => 'AUTRE', 'nom' => 'Ma Boutique de Lyon'])` ; `->call('save')` ; `app(ModifierEtablissementAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), ['code' => 'AUTRE', 'nom' => 'Lyon Centre'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsEnabled('code')
3. ->assertHasNoFormErrors()
4. $this->assertSame(['MABOUT', 'Ma Boutique de Lyon'], [$magasin->fresh()->code, $magasin->fresh()->nom])
5. $this->assertSame(['MABOUT', 'Lyon Centre'], [$magasin->fresh()->code, $magasin->fresh()->nom])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_sans_vente_garde_son_code_modifiable_apres_les_commandes_de_la_nuit`

- **Ligne** : 653
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_activite_et_nomenclature`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 01:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:cloturer-caisses-automatiquement')` ; `->fillForm(['code' => 'LYON1'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertHasNoFormErrors()
4. $this->assertSame('LYON1', $magasin->fresh()->code)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_premier_document_d_un_autre_magasin_ne_rend_pas_le_code_definitif`

- **Ligne** : 670
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_code_definitif_des_le_premier_document`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['code' => 'LYON3'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('LYON3', $magasin->fresh()->code)
4. $this->assertTrue($autre->fresh()->aNumeroteUnDocument())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_valeur_prise_pendant_l_enregistrement_est_refusee_comme_par_la_validation`

- **Ligne** : 700
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_champs_du_repertoire_refuses_de_l_ecran`
- **Données de départ** : préparation : DataProvider ; fabriques : `Magasin (for)` ; aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm([...$saisie, 'nom' => 'Ma Boutique de Lyon'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors([$champ => fn (array $reglesEnEchec, array $messages): bool => $messages === [$champ === 'code' ? CodeMagasinLibre::MESSAGE_DEJA_UTILISE : SiretsDesMagasins::MESSAGE_SIRET_RESERVE]])
3. $this->assertSame(['MABOUT', 'Ma Boutique'], [$magasin->fresh()->code, $magasin->fresh()->nom])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_autre_doublon_n_est_pas_attribue_au_code`

- **Ligne** : 726
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_code_d_un_autre_etablissement`
- **Données de départ** : fabriques : `Magasin` ; aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['nom' => 'Ma Boutique de Lyon'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $fiche->call('save'), UniqueConstraintViolationException::class)
3. $this->assertSame('Ma Boutique', $magasin->fresh()->nom)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_d_adresse_qui_change_le_territoire_de_tva_est_refuse`

- **Ligne** : 743
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_demenagement_dans_un_autre_territoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `->fillForm(['code_postal' => '97200', 'ville' => 'Fort-de-France'])` ; `->call('save')` ; `->callAction('changerLeSiret', ['nic' => substr($fortDeFrance, 9), 'mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['code_postal' => fn (array $reglesEnEchec, array $messages): bool => $messages === [ModifierEtablissementAction::MESSAGE_TERRITOIRE_CHANGE]])
3. ->assertNotified(ChangerSiretAction::MESSAGE_TERRITOIRE_CHANGE)
4. $this->assertSame(['75001', $magasin->siret], [$magasin->fresh()->code_postal, $magasin->fresh()->siret])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nic_se_corrige_avant_la_validation_seulement`

- **Ligne** : 765
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_verification_datee_seulement_par_une_entree_active`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['nic' => $nic])` ; `->call('save')` ; `app(ModifierEtablissementAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->fresh(), ['nic' => substr($ancien, 9)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame($magasin->societe->siren.$nic, $magasin->fresh()->siret)
4. $this->assertSame([['parametre' => 'siret', 'magasin' => ['id' => $magasin->id, 'nom' => 'Ma Boutique'], 'ancienne_valeur' => $ancien, 'nouvelle_valeur' => $magasin->societe->siren.$nic]], $this->changementsDeSiret($magasin),)
5. ->assertFormFieldIsHidden('nic')
6. $this->assertThrows(fn () => app(ModifierEtablissementAction::class)->handle($this->proprietaireDe($magasin), $magasin->fresh(), ['nic' => substr($ancien, 9)]), LogicException::class, ModifierEtablissementAction::MESSAGE_SIRET_SOCIETE_VALIDEE,)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modification_s_inscrit_au_journal_d_audit`

- **Ligne** : 791
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_coche_je_vends_moi_meme_ici_a_la_creation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fillForm(['nom' => 'Ma Boutique de Lyon', 'code' => 'MABOUT'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame([['nom' => 'Ma Boutique'], ['nom' => 'Ma Boutique de Lyon'], $magasin->id], [$entree->anciennes_valeurs, $entree->nouvelles_valeurs, (int) $entree->magasin_id])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_le_siret_exige_sirene_garde_le_magasin_et_reserve_l_ancien`

- **Ligne** : 809
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_a_l_historique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->vendre($magasin)` ; `->callAction('changerLeSiret', ['nic' => substr($nouveau, 9), 'mot_de_passe' => 'devine-au-hasard'])` ; `->callAction('changerLeSiret', ['nic' => substr($ferme, 9), 'mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `->callAction('changerLeSiret', ['nic' => substr($nouveau, 9), 'mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified(MotDePasseRedemande::MESSAGE)
3. ->assertNotified(ControleSirene::MOTIF_ETABLISSEMENT_FERME)
4. ->assertNotified(ChangerSiretAction::MESSAGE_INSEE_INJOIGNABLE)
5. $this->assertSame($ancien, $magasin->fresh()->siret)
6. ->assertNotified("Le SIRET du magasin est désormais {$nouveau}.")
7. $this->assertSame([$nouveau, 'MABOUT', '75011', 'PARIS'], [$demenage->siret, $demenage->code, $demenage->code_postal, $demenage->ville])
8. $this->assertNotNull($demenage->etablissement_verifie_le)
9. $this->assertSame([$ticket->id], app(TenantContext::class)->runAs($demenage, fn (): array => Facture::query()->pluck('id')->all()))
10. $this->assertSame([[$ancien, true, false], [$nouveau, false, false]], SiretMagasin::query()->where('magasin_id', $magasin->id)->orderBy('id')->get()->map(fn (SiretMagasin $ligne): array => [$ligne->siret, $ligne->retire_le !== null, $ligne->libere_le !== null])->all(),)
11. $this->assertTrue(SiretsDesMagasins::estReserve($ancien))
12. $this->assertThrows(fn () => $this->ouvrirUnAutreMagasin($magasin, ['nic' => substr($ancien, 9)]), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [SiretsDesMagasins::MESSAGE_SIRET_RESERVE]])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_de_siret_s_inscrit_au_jet_270_et_les_documents_emis_gardent_l_ancien`

- **Ligne** : 844
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_a_l_historique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `$this->vendre($magasin)` ; `->callAction('changerLeSiret', ['nic' => substr($nouveau, 9), 'mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `app(TenantContext::class)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['parametre' => 'siret', 'magasin' => ['id' => $magasin->id, 'nom' => 'Ma Boutique'], 'ancienne_valeur' => $ancien, 'nouvelle_valeur' => $nouveau]], $this->changementsDeSiret($magasin))
3. $this->assertSame([$ancien, $nouveau], [$entree->anciennes_valeurs['siret'], $entree->nouvelles_valeurs['siret']])
4. $this->assertSame([$ancien, $ancien], [$avant->fresh()->emetteur()->siret, $avant->fresh()->enregistrementDeVente->contenuSigne()['magasin']['siret']])
5. $this->assertSame([$nouveau, $nouveau], [$apres->fresh()->emetteur()->siret, $apres->fresh()->enregistrementDeVente->contenuSigne()['magasin']['siret']])
6. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_etablissement_principal_n_a_aucun_effet_sur_les_reglages`

- **Ligne** : 871
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_un_principal_par_societe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->callAction('choisirCommePrincipal')` ; `->callAction('retirerCommePrincipal')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([false, true], [$lyon->fresh()->est_etablissement_principal, $villeurbanne->fresh()->est_etablissement_principal])
3. $this->assertSame($reglages, $lyon->societe->fresh()->only(['regime_tva', 'option_debits_tva', 'mois_fin_exercice', 'raison_sociale']))
4. $this->assertEquals($emetteurs, [Emetteur::duMagasin($lyon->fresh()), Emetteur::duMagasin($villeurbanne->fresh())])
5. $this->assertSame([[null, 'Lyon'], ['Lyon', 'Villeurbanne']], array_map(fn (EntreeAudit $entree): array => [$entree->anciennes_valeurs['etablissement_principal']['nom'] ?? null, $entree->nouvelles_valeurs['etablissement_principal']['nom']], $this->entreesDAudit($lyon->societe, ActionAuditee::EtablissementPrincipalChoisi)),)
6. ->assertActionHidden('choisirCommePrincipal')
7. ->assertActionHidden('retirerCommePrincipal')
8. $this->assertSame(0, Magasin::query()->where('societe_id', $lyon->societe_id)->where('est_etablissement_principal', true)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_magasin_d_une_autre_societe_repond_404`

- **Ligne** : 899
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(MagasinResource::getUrl('edit', ['record' => $ailleurs, 'tenant' => $magasin->societe]))` ; `$this->get(MagasinResource::getUrl('edit', ['record' => $magasin, 'tenant' => $magasin->societe]))` ; `$this->get(MagasinResource::getUrl('edit', ['record' => $horsSelection, 'tenant' => $magasin->societe]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. ->assertOk()
5. ->assertNotFound()
6. ->assertOk()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_qui_gere_les_magasins_ouvre_la_fiche_d_un_magasin`

- **Ligne** : 920
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_activite_gardee_par_ses_documents`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMagasins::class)` ; `Livewire::test(ModifierMagasin::class, ['record' => $magasin->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('edit', $magasin)
3. ->assertForbidden()
4. ->assertTableActionVisible('edit', $magasin)
5. ->assertForbidden()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_gestes_du_cycle_de_vie_s_offrent_selon_le_compte_et_l_etat_du_magasin`

- **Ligne** : 943
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Etablissements/ListeDesEtablissementsTest` · `test_menu_d_une_carte_selon_les_gestes_acceptes`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `->callAction('fermer', ['motif' => MotifFermeture::Temporaire->value, 'mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `->callAction('ceder', ['confirmation' => 'Boutique cédée', 'mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `->callAction('rouvrir', ['mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (22) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionVisible('fermer')
3. ->assertActionHidden('ceder')
4. ->assertActionHidden('rouvrir')
5. ->assertActionVisible('ceder')
6. ->assertNotified('Le magasin Ma Boutique est fermé.')
7. ->assertActionHidden('fermer')
8. ->assertActionVisible('ceder')
9. ->assertActionVisible('rouvrir')
10. ->assertSeeText('Fermé temporairement')
11. ->assertActionHidden('ceder')
12. ->assertActionVisible('rouvrir')
13. ->assertActionHidden('rouvrir')
14. ->assertActionHidden('changerLeSiret')
15. ->assertActionHidden('save')
16. ->assertFormFieldIsDisabled('nom')
17. ->assertSeeText('Cédé')
18. $this->assertSame([StatutMagasin::Ferme, true], [$magasin->fresh()->statut, $cede->fresh()->aEteCede()])
19. ->assertNotified('Le magasin Ma Boutique est rouvert.')
20. $this->assertSame(StatutMagasin::Actif, $magasin->fresh()->statut)
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ferme_se_cede_depuis_sa_fiche`

- **Ligne** : 984
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_cede_ne_se_rouvre_pas`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `->callAction('fermer', ['motif' => MotifFermeture::Cessation->value, 'mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `->mountAction('ceder')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeText('le magasin, déjà fermé, ne se rouvrira plus, et il n\'est ni rouvert ni recontrôlé au répertoire Sirene pour être cédé.')
3. ->assertNotified('Le magasin Ma Boutique est cédé : la valeur de son stock sorti vous est remise dans vos notifications.')
4. ->assertActionHidden('ceder')
5. ->assertActionHidden('rouvrir')
6. ->assertSeeText('Cédé')
7. $this->assertSame(MotifFermeture::Cession, $magasin->fresh()->motif_fermeture)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avant_la_validation_la_fiche_rouvre_un_magasin_ferme_sans_jamais_proposer_de_le_ceder`

- **Ligne** : 1007
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_cede_ne_se_rouvre_pas`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLaFiche()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE_DU_PROPRIETAIRE`.
- **Geste** : `->callAction('fermer', ['motif' => MotifFermeture::Temporaire->value, 'mot_de_passe' => self::MOT_DE_PASSE_DU_PROPRIETAIRE])` ; `->mountAction('rouvrir')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('ceder')
3. ->assertActionHidden('ceder')
4. ->assertSeeText('Votre société n\'étant pas encore validée, le magasin rouvert ne vend qu\'après sa validation, qui le met en activité avec vos autres magasins ouverts.')
5. ->assertNotified('Le magasin Ma Boutique est rouvert : il vendra une fois votre société validée.')
6. ->assertActionHidden('rouvrir')
7. $this->assertSame(StatutMagasin::Actif, $magasin->fresh()->statut)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
