# `tests/Feature/Facturation/ConstructeurLigneDocumentTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (9)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 41 ; sorts : adapter 9

## `test_l_apercu_calcule_les_lignes_completes_par_cle_et_ignore_les_autres`

- **Ligne** : 28
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Service` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['ecran'], array_keys($apercu->lignes))
2. $this->assertSame(['20.00', '30.00', '6.00', '36.00'], [$apercu->lignes['ecran']['taux_tva'], $apercu->lignes['ecran']['montant_ht'], $apercu->lignes['ecran']['montant_tva'], $apercu->lignes['ecran']['montant_ttc'],])
3. $this->assertSame(['total_ht' => '30.00', 'total_tva' => '6.00', 'total_ttc' => '36.00'], $apercu->totaux)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_ignore_un_produit_d_un_autre_magasin`

- **Ligne** : 55
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $apercu->lignes)
2. $this->assertSame('0.00', $apercu->totaux['total_ttc'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_d_une_vente_professionnelle_n_ajuste_que_les_lignes_completes`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['premiere' => ['0.09', '0.01', '0.10'], 'deuxieme' => ['0.08', '0.02', '0.10'], 'troisieme' => ['0.08', '0.02', '0.10']], array_map(fn (array $ligne): array => [$ligne['montant_ht'], $ligne['montant_tva'], $ligne['montant_ttc']], $apercu->lignes),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_d_une_vente_professionnelle_aux_montants_absurdes_est_vide`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Service` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $apercu->lignes)
2. $this->assertSame('0.00', $apercu->totaux['total_ttc'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_enregistrees_se_rangent_dans_leur_ordre_avec_leur_article`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Service (auPrixDe)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([[0, 'Cahier', 'CAH-1', '0.00'], [1, 'Pose', null, '0.00'],], array_map(fn (array $ligne): array => [$ligne['ordre'], $ligne['description'], $ligne['reference'], $ligne['montant_ttc']], array_values($document->lignes)))
2. $this->assertSame(['20.00' => ['montant_ht' => '0.00', 'montant_tva' => '0.00', 'montant_ttc' => '0.00']], $document->parTaux)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_impossible_est_refusee_avec_son_motif`

- **Ligne** : 145
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit`, `Service` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => $construire(['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ttc' => '-0.01']), InvalidArgumentException::class, 'Le PU TTC d\'une ligne ne peut pas être négatif.')
2. $this->assertThrows(fn () => $construire(['produit_id' => $produit->id, 'quantite' => 1, 'remise_pourcentage' => '100.01']), InvalidArgumentException::class, 'La remise doit être comprise entre 0 et 100 %.')
3. $this->assertThrows(fn () => $construire(['service_id' => $sansPrix->id, 'quantite' => 1]), InvalidArgumentException::class, 'Le prix du service « Conseil » n\'est pas fixé : demandez à un responsable.')
4. $this->assertThrows(fn () => $construire(['produit_id' => $produit->id + 1000, 'quantite' => 1]), fn (ModelNotFoundException $introuvable): bool => $introuvable->getModel() === Produit::class && $introuvable->getIds() === [$produit->id + 1000])
5. $this->assertThrows(fn () => $construire(['service_id' => $sansPrix->id + 1000, 'quantite' => 1]), fn (ModelNotFoundException $introuvable): bool => $introuvable->getModel() === Service::class && $introuvable->getIds() === [$sansPrix->id + 1000])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_apercu_ecarte_ce_qui_n_est_pas_une_ligne_et_garde_les_autres_dans_leur_ordre`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['premiere' => 0, 'seconde' => 2], array_map(fn (array $ligne): int => $ligne['ordre'], $apercu->lignes))
2. $this->assertSame('36.00', $apercu->totaux['total_ttc'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_d_un_identifiant_booleen_ou_decimal_prend_la_fiche_que_php_lit_sous_cette_cle`

- **Ligne** : 211
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinAuxFichesUnEtDouze()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['choisie' => 12, 'forgee' => $cle], array_map(fn (array $ligne): int => $ligne[$champ], $apercu->lignes))
2. $this->expectException(InvalidArgumentException::class)
3. $this->expectExceptionMessage('figure sur deux lignes')
4. $this->assertSame([12, $cle], array_column($document->lignes, $champ))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_d_un_identifiant_booleen_ou_decimal_sans_fiche_sous_sa_cle_est_ignoree_par_l_apercu_et_refusee_a_l_enregistrement`

- **Ligne** : 255
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `magasinAuxFichesUnEtDouze()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstructeurLigneDocument::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['choisie'], array_keys($apercu->lignes))
2. $this->assertThrows(fn () => app(ConstructeurLigneDocument::class)->construireToutes([$forgee], $contexte), fn (ModelNotFoundException $introuvable): bool => $introuvable->getModel() === $modele && $introuvable->getIds() === [$cle])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
