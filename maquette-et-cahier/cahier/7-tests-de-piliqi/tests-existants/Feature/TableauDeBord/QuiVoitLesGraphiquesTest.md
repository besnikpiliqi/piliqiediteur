# `tests/Feature/TableauDeBord/QuiVoitLesGraphiquesTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (13), 14 (1)
- **Objet** : Tableau de bord et graphiques.
- **Tests** : 14 ; **assertions** (développées dans les aides) : 119 ; sorts : adapter 13, retirer 1

## `test_le_proprietaire_voit_tout_sur_tous_ses_magasins`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id, $villeurbanne->id], $perimetre->magasins()->sortBy('id')->modelKeys())
3. $this->assertSame(Graphique::cases(), $perimetre->graphiquesVisibles())
4. $this->assertSame(Graphique::EcartDesPrixDAchat, $perimetre->graphiquesVisibles()[count(Graphique::cases()) - 1], 'La carte de l\'écart des prix d\'achat est la dernière du catalogue.')
5. $this->assertTrue(app(PerimetreDesGraphiques::class)->voitLesGraphiquesDuMagasin($proprietaire, $lyon))
6. $this->assertTrue(app(PerimetreDesGraphiques::class)->voitLesGraphiquesDuMagasin($proprietaire, $villeurbanne))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_les_voit_qu_avec_la_case_et_dans_sa_portee`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($graphiques->voitLesGraphiquesDeLaSociete($sansLaCase, $lyon->societe))
3. $this->assertFalse($graphiques->voitLesGraphiquesDuMagasin($sansLaCase, $lyon))
4. $this->assertThrows(fn () => $graphiques->deLaSociete($sansLaCase, $lyon->societe), AuthorizationException::class, PerimetreDesGraphiques::REFUS)
5. $this->assertTrue($graphiques->voitLesGraphiquesDeLaSociete($avecLaCase, $lyon->societe))
6. $this->assertSame([$lyon->id], $graphiques->deLaSociete($avecLaCase, $lyon->societe)->magasins()->modelKeys())
7. $this->assertTrue($graphiques->voitLesGraphiquesDuMagasin($avecLaCase, $lyon))
8. $this->assertFalse($graphiques->voitLesGraphiquesDuMagasin($avecLaCase, $villeurbanne))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ne_les_voit_qu_avec_la_case_dans_son_magasin`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($graphiques->voitLesGraphiquesDuMagasin($sansLaCase, $lyon))
3. $this->assertTrue($graphiques->voitLesGraphiquesDuMagasin($avecLaCase, $lyon))
4. $this->assertFalse($graphiques->voitLesGraphiquesDuMagasin($avecLaCase, $villeurbanne))
5. $this->assertSame([$lyon->id], $graphiques->duMagasin($avecLaCase, $lyon)->magasins()->modelKeys())
6. $this->assertNotContains(Graphique::ChiffreDAffairesParMagasin, $graphiques->duMagasin($avecLaCase, $lyon)->graphiquesVisibles(), 'Le panneau d\'un magasin ne laisse deviner aucun autre magasin.')
7. $this->assertThrows(fn () => $graphiques->deLaSociete($avecLaCase, $lyon->societe), AuthorizationException::class)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ou_un_observateur_ne_les_voit_jamais`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->membre($lyon, $role, [PermissionRegistry::GRAPHIQUES_VOIR]), LogicException::class, AffectationsDesMembres::MESSAGE_REFUSEES_AUX_VENDEURS)
3. $this->assertFalse(app(PerimetreDesGraphiques::class)->voitLesGraphiquesDuMagasin($compte, $lyon), $role->value)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_collaborateur_a_qui_le_client_est_confie_voit_ses_graphiques`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `collaborateurDuCabinetLie()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([$lyon->id, $villeurbanne->id], $graphiques->duClient($confie, $lien)->magasins()->sortBy('id')->modelKeys())
5. $this->assertThrows(fn () => $graphiques->duClient($autre, $lien), AuthorizationException::class, PerimetreDesGraphiques::REFUS)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_a_qui_le_client_retire_les_achats_n_a_aucun_graphique_d_achats`

- **Ligne** : 156
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PerimetreDesGraphiques::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNotContains($absent, $visibles, $absent->getLabel())
5. $this->assertContains(Graphique::ChiffreDAffairesParMois, $visibles)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_aux_consultations_par_defaut_voit_la_carte_de_l_ecart_des_prix_d_achat`

- **Ligne** : 175
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : aides : `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PerimetreDesGraphiques::class)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client »).
- **Ce que les assertions deviennent** : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertContains(Graphique::EcartDesPrixDAchat, $visibles)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_declare_limite_a_un_magasin_ne_voit_que_lui`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaireDe($lyon), $declaration, $declaration->autorisations(), [$lyon->id])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id], $graphiques->delExpertComptable($marc->refresh())->magasins()->modelKeys())
3. $this->assertContains(Graphique::EcartDesPrixDAchat, $graphiques->delExpertComptable($marc)->graphiquesVisibles())
4. $this->assertTrue($graphiques->voitLesGraphiquesDuMagasin($marc, $lyon))
5. $this->assertFalse($graphiques->voitLesGraphiquesDuMagasin($marc, $villeurbanne))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_non_verifie_ou_dont_le_lien_a_pris_fin_ne_voit_rien`

- **Ligne** : 210
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->changerLeStatut($cabinet, StatutSociete::Suspendue)` ; `$this->changerLeStatut($cabinet, StatutSociete::Active)` ; `app(MettreFinAuLienAction::class)` ; `->handle($this->proprietaireDe($lyon), $lien)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => $graphiques->duClient($collaborateur->refresh(), $lien), AuthorizationException::class)
5. $this->assertFalse($graphiques->voitLesGraphiquesDuMagasin($collaborateur, $lyon))
6. $this->assertCount(2, $graphiques->duClient($collaborateur->refresh(), $lien)->magasins(), 'Revenu actif et vérifié, le cabinet revoit son client.')
7. $this->assertThrows(fn () => $graphiques->duClient($collaborateur->refresh(), $lien->refresh()), AuthorizationException::class)
8. $this->assertFalse($graphiques->voitLesGraphiquesDuMagasin($collaborateur, $lyon))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_directe_ne_donne_aucun_graphique_a_un_vendeur`

- **Ligne** : 237
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `$this->get(Dashboard::getUrl(panel: 'app', tenant: $lyon))` ; `$this->get(TableauDeBordDeLaSociete::getUrl(panel: 'app', tenant: $lyon))` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'magasin'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertDontSeeLivewire(GraphiquesDuMagasin::class)
4. ->assertForbidden()
5. ->assertForbidden()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_directe_ne_donne_aucun_graphique_a_un_administrateur_sans_la_case`

- **Ligne** : 254
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)`.
- **Geste** : `app(TenantContext::class)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'societe'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertDontSeeLivewire(GrilleDesGraphiques::NOM)
4. ->assertForbidden()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_directe_de_la_page_d_un_client_ne_s_ouvre_qu_au_collaborateur_confie`

- **Ligne** : 271
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `collaborateurDuCabinetLie()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($autre)` ; `$this->actingAs($confie)`.
- **Geste** : `$this->get($adresse)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'cabinet', 'lien' => (string) $lien->uuid])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertNotFound()
5. ->assertForbidden()
6. ->assertOk()
7. ->assertSeeLivewire(GrilleDesGraphiques::NOM)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_sans_magasin_n_offre_pas_de_graphiques_et_sa_page_le_dit`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `proprietaireDuCabinet()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaireDuCabinet)`.
- **Geste** : `$this->accepterLInvitation($this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test'))` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'dirigeant@entreprise.test')` ; `app(PerimetreDesGraphiques::class)` ; `Livewire::test(ListClientsDuCabinet::class)` ; `Livewire::test(FicheDuClient::class, ['record' => $sansMagasin->getRouteKey()])` ; `Livewire::test(FicheDuClient::class, ['record' => $avecMagasin->getRouteKey()])` ; `app(TenantContext::class)` ; `$this->get(ClientDuCabinetResource::getUrl('graphiques', ['record' => $sansMagasin], panel: 'cabinet', tenant: $cabinet))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A7 : le cabinet a ses propres établissements (`CLAUDE.md`, « Produit »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
  - A12 : la part d'une société sans aucun établissement sort de l'assertion (`societe-et-etablissements.md`, 08/12/2026).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse(app(PerimetreDesGraphiques::class)->voitLesGraphiquesDuClient($proprietaireDuCabinet, $sansMagasin))
5. $this->assertTrue(app(PerimetreDesGraphiques::class)->voitLesGraphiquesDuClient($proprietaireDuCabinet, $avecMagasin))
6. ->assertTableActionHidden('graphiques', $sansMagasin->getKey())
7. ->assertTableActionVisible('graphiques', $avecMagasin->getKey())
8. ->assertTableColumnStateSet('magasins', 0, $sansMagasin->getKey())
9. ->assertTableColumnStateSet('magasins', 2, $avecMagasin->getKey())
10. ->assertActionHidden('graphiques')
11. ->assertActionVisible('graphiques')
12. ->assertOk()
13. ->assertSee(GraphiquesDuClient::SANS_MAGASIN)
14. ->assertDontSeeLivewire(GrilleDesGraphiques::NOM)
15. ->assertOk()
16. ->assertSeeLivewire(GrilleDesGraphiques::NOM)
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_grille_se_charge_en_differe_sur_les_pages_qui_la_montent`

- **Ligne** : 352
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : DataProvider ; aides : `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `app(TenantContext::class)` ; `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ QuiVoitLesGraphiquesTest::deuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertSeeLivewire(GrilleDesGraphiques::NOM)
6. $this->assertStringContainsString('__lazyLoad', (string) $reponse->getContent())
7. $this->assertStringNotContainsString('CA HT du mois', (string) $reponse->getContent())
8. $this->assertStringNotContainsString('piliqi-graphiques__filtres', (string) $reponse->getContent())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
