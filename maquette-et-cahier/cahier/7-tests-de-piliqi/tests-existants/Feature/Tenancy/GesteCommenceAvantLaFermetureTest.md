# `tests/Feature/Tenancy/GesteCommenceAvantLaFermetureTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 41 ; sorts : adapter 3

## `test_un_geste_commence_avant_la_fermeture_du_magasin_est_refuse_sans_rien_ecrire`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MAGASIN_FERME`.
- **Geste** : `$this->fermerSansQueLeMagasinActifLeSache($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (28) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, FactureAchat::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::creerUneFactureDAchat()
3. $this->assertSame(1, FactureAchat::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::supprimerUnBrouillonDAchat()
4. $this->assertSame([1, 1], [Facture::query()->count(), $brouillon->lignes()->count()]) ⟵ GesteCommenceAvantLaFermetureTest::supprimerUnBrouillonDeFacture()
5. $this->assertSame(2, $brouillon->lignes()->sole()->quantite) ⟵ GesteCommenceAvantLaFermetureTest::modifierUnBrouillonDeFacture()
6. $this->assertSame(0, Facture::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::creerUneFacture()
7. $this->assertNotSoftDeleted($devis) ⟵ GesteCommenceAvantLaFermetureTest::supprimerUnDevis()
8. $this->assertSame(1, $devis->lignes()->sole()->quantite) ⟵ GesteCommenceAvantLaFermetureTest::modifierUnDevis()
9. $this->assertSame(StatutDevis::Envoye, $devis->fresh()->statut) ⟵ GesteCommenceAvantLaFermetureTest::accepterUnDevis()
10. $this->assertSame(StatutDevis::Envoye, $devis->fresh()->statut) ⟵ GesteCommenceAvantLaFermetureTest::refuserUnDevis()
11. $this->assertSame(0, Facture::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::convertirUnDevis()
12. $this->assertSame(0, Devis::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::creerUnDevis()
13. $this->assertNotSoftDeleted($client) ⟵ GesteCommenceAvantLaFermetureTest::archiverUnClient()
14. $this->assertSoftDeleted($client) ⟵ GesteCommenceAvantLaFermetureTest::restaurerUnClient()
15. $this->assertTrue(PanierCaisse::query()->get()->every(fn (PanierCaisse $panier): bool => array_keys($panier->lignes) === ['coque'])) ⟵ GesteCommenceAvantLaFermetureTest::enregistrerLePanier()
16. $this->assertSame(0, PanierCaisse::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::abandonnerLaVente()
17. $this->assertNull($devis->fresh()->numero) ⟵ GesteCommenceAvantLaFermetureTest::numeroterUnDevis()
18. $this->assertSame([null, 0], [$devis->fresh()->numero, EnvoiDocument::query()->count()]) ⟵ GesteCommenceAvantLaFermetureTest::envoyerUnDevis()
19. Queue::assertNothingPushed() ⟵ GesteCommenceAvantLaFermetureTest::envoyerUnDevis()
20. $this->assertSame(0, InventaireOuverture::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::saisirUnInventaire()
21. $this->assertSame(10, $inventaire->lignes()->sole()->quantite) ⟵ GesteCommenceAvantLaFermetureTest::modifierUnInventaire()
22. $this->assertSame([1, 1], [InventaireOuverture::query()->count(), $inventaire->lignes()->count()]) ⟵ GesteCommenceAvantLaFermetureTest::supprimerUnInventaire()
23. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ GesteCommenceAvantLaFermetureTest::fermerSansQueLeMagasinActifLeSache()
24. $this->assertFalse(app(TenantContext::class)->magasin()->estFerme()) ⟵ GesteCommenceAvantLaFermetureTest::fermerSansQueLeMagasinActifLeSache()
25. $this->assertThrows($faire, LogicException::class, self::MAGASIN_FERME)
26. $this->assertSame($evenements, $this->evenements())
27. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
28. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_preuve_commencee_avant_la_fermeture_s_enregistre_encore`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Entrée à créer** : `tests/Feature/Tenancy/GesteCommenceAvantLaFermetureTest` · `test_une_preuve_commencee_avant_la_fermeture_s_enregistre_encore` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermerSansQueLeMagasinActifLeSache($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, BordereauDetaxe::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::noterUnBordereau()
3. $this->assertSame(0, PreuveOperation::query()->count()) ⟵ GesteCommenceAvantLaFermetureTest::noterUnePreuve()
4. $this->assertSame($magasin, app(TenantContext::class)->magasin()) ⟵ GesteCommenceAvantLaFermetureTest::fermerSansQueLeMagasinActifLeSache()
5. $this->assertFalse(app(TenantContext::class)->magasin()->estFerme()) ⟵ GesteCommenceAvantLaFermetureTest::fermerSansQueLeMagasinActifLeSache()
6. $this->assertSame(1, $geste === 'noterUnBordereau' ? BordereauDetaxe::query()->count() : PreuveOperation::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_suspendu_depuis_l_ouverture_de_son_ecran_ne_fait_plus_rien`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_compte_suspendu_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($faire, AuthorizationException::class, LecteurDesDroits::REFUS)
3. $this->assertSame($evenements, $this->evenements())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
