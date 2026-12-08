# `tests/Feature/Calendrier/ContenuSigneDeReferenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Calendrier de chaque établissement et contenu signé.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 11 ; sorts : adapter 2, garder 1

## `test_le_contenu_signe_d_un_ticket_d_une_facture_d_un_avoir_et_d_une_consultation_vies_reste_identique`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/ContenuSigneTest` · `test_dates_avec_leur_decalage_et_horodatage_utc`
- **Entrée à créer** : `tests/Feature/Calendrier/ContenuSigneDeReferenceTest` · `test_le_contenu_signe_d_un_ticket_d_une_facture_d_un_avoir_et_d_une_consultation_vies_reste_identique` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit`, `Client`, `Client (etranger)` ; aides : `magasinDeReference()` ; horloge : `$this->travelTo($instant)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $allemand, [['produit_id' => $vis->id, 'quantite' => 12]], [ 'nature_…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $allemand, [['produit_id' => $vis->id, 'quantite' => 12]], [ 'nature_operation' => NatureOperation::LivraisonIntracommunauta…` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $particulier, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($this->contenuDeReference($reference), $contenus)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_contenu_signe_d_un_magasin_d_outre_mer_porte_le_decalage_et_le_jour_de_son_territoire`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/ContenuSigneTest` · `test_dates_avec_leur_decalage_et_horodatage_utc`
- **Données de départ** : fabriques : `Produit`, `Client`, `Client (professionnel)` ; aides : `magasinDOutreMer()` ; horloge : `$this->travelTo(self::enUtc('2026-11-17 00:00:00'))` ; `$this->travelTo(self::enUtc('2026-12-31 20:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $martinique, '2026-11-16')` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $hotel, [['produit_id' => $vanille->id, 'quantite' => 3]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $hotel, [['produit_id' => $vanille->id, 'quantite' => 3]])` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $hotel, [['ligne_facture_id' => $facture->lignes->sole()->id, 'quantite' => 1]], 'Retour')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($this->contenuDeReference('outre-mer'), $contenus)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_structure_nouvelle_du_contenu_signe_prend_une_nouvelle_version_du_module_fiscal`

- **Ligne** : 183
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Unit/Calendrier/ContenuSigneTest` · `test_dates_avec_leur_decalage_et_horodatage_utc`
- **Entrée à créer** : `tests/Feature/Calendrier/ContenuSigneDeReferenceTest` · `test_une_structure_nouvelle_du_contenu_signe_prend_une_nouvelle_version_du_module_fiscal` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `STRUCTURES_SIGNEES`, `MEME_STRUCTURE_QUE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(array_values(array_unique($propres)), array_values($propres), 'Deux versions du module fiscal ne signent jamais la même structure, sauf une version qui change le module sans changer le contenu signé du site réel.')
2. $this->assertSame(self::STRUCTURES_SIGNEES[$precedente], self::STRUCTURES_SIGNEES[$version], "La version {$version} signe la structure de la {$precedente}.")
3. $this->assertSame($structure, self::STRUCTURES_SIGNEES[ModuleFiscal::VERSION] ?? null, "La structure du contenu signé ({$structure}) n'est pas celle de la version ".ModuleFiscal::VERSION.' du module fiscal : passez-le à une nouvelle version et ajoutez-la à STRUCTURES_SIGNEES.',)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
