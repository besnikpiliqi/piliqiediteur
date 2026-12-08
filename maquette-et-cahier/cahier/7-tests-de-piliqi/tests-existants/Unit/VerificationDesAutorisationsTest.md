# `tests/Unit/VerificationDesAutorisationsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Règles des comptes et des autorisations.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 26 ; sorts : adapter 3

## `test_une_autorisation_de_societe_inconnue_est_refusee_et_nommee`

- **Ligne** : 25
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->fail("Refus attendu : {$message}") ⟵ VerificationDesAutorisationsTest::assertRefus()
2. $this->assertSame($message, $refus->getMessage()) ⟵ VerificationDesAutorisationsTest::assertRefus()
3. $this->assertRefus('Autorisation inconnue : societe.tout_faire', fn () => AutorisationsSociete::verifierConnues([AutorisationsSociete::MAGASINS_GERER, 'societe.tout_faire']))
4. $this->fail("Refus attendu : {$message}") ⟵ VerificationDesAutorisationsTest::assertRefus()
5. $this->assertSame($message, $refus->getMessage()) ⟵ VerificationDesAutorisationsTest::assertRefus()
6. $this->assertRefus('Autorisation inconnue : 12', fn () => AutorisationsSociete::verifierConnues([12]))
7. $this->fail("Refus attendu : {$message}") ⟵ VerificationDesAutorisationsTest::assertRefus()
8. $this->assertSame($message, $refus->getMessage()) ⟵ VerificationDesAutorisationsTest::assertRefus()
9. $this->assertRefus('Autorisation inconnue : array', fn () => AutorisationsSociete::verifierConnues([[AutorisationsSociete::MAGASINS_GERER]]))
10. $this->assertSame([AutorisationsSociete::MAGASINS_GERER, AutorisationsSociete::RESPONSABLES_NOMMER], AutorisationsSociete::verifierConnues([AutorisationsSociete::RESPONSABLES_NOMMER, AutorisationsSociete::MAGASINS_GERER, AutorisationsSociete::RESPONSABLES_NOMMER]),)
~~~~~

## `test_une_autorisation_qui_ne_s_accorde_pas_a_un_cabinet_est_refusee_et_nommee`

- **Ligne** : 37
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_expert_comptable_sans_autorisations`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (13) :

~~~~~
1. $this->fail("Refus attendu : {$message}") ⟵ VerificationDesAutorisationsTest::assertRefus()
2. $this->assertSame($message, $refus->getMessage()) ⟵ VerificationDesAutorisationsTest::assertRefus()
3. $this->assertRefus('Autorisation qui ne s\'accorde pas à un cabinet : Factures : créer', fn () => PermissionRegistry::verifierDuCabinet([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_CREATE], TypeDActivite::Commerce))
4. $this->fail("Refus attendu : {$message}") ⟵ VerificationDesAutorisationsTest::assertRefus()
5. $this->assertSame($message, $refus->getMessage()) ⟵ VerificationDesAutorisationsTest::assertRefus()
6. $this->assertRefus('Autorisation qui ne s\'accorde pas à un cabinet : facture.tout_faire', fn () => PermissionRegistry::verifierDuCabinet(['facture.tout_faire'], TypeDActivite::Commerce))
7. $this->fail("Refus attendu : {$message}") ⟵ VerificationDesAutorisationsTest::assertRefus()
8. $this->assertSame($message, $refus->getMessage()) ⟵ VerificationDesAutorisationsTest::assertRefus()
9. $this->assertRefus('Autorisation qui ne s\'accorde pas à un cabinet : int', fn () => PermissionRegistry::verifierDuCabinet([7], TypeDActivite::Commerce))
10. $this->fail("Refus attendu : {$message}") ⟵ VerificationDesAutorisationsTest::assertRefus()
11. $this->assertSame($message, $refus->getMessage()) ⟵ VerificationDesAutorisationsTest::assertRefus()
12. $this->assertRefus('Autorisation qui ne s\'accorde pas seule à un cabinet : '.PermissionRegistry::libelles()[PermissionRegistry::FACTURE_VIEW_TOUTES].' (cochez « Factures : voir toutes celles du magasin »)', fn () => PermissionRegistry::verifierDuCabinet([PermissionRegistry::CLIENT_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES], TypeDActivite::Commerce))
13. $this->assertSame([PermissionRegistry::CLIENT_VIEW, PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES], PermissionRegistry::verifierDuCabinet([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::CLIENT_VIEW, PermissionRegistry::FACTURE_VIEW], TypeDActivite::Commerce),)
~~~~~

## `test_un_client_ne_propose_a_son_cabinet_que_les_libelles_de_ce_qu_il_peut_lui_accorder`

- **Ligne** : 51
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Entrée à créer** : `tests/Unit/VerificationDesAutorisationsTest` · `test_un_client_ne_propose_a_son_cabinet_que_les_libelles_de_ce_qu_il_peut_lui_accorder` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($attendues, array_keys($libelles), $type->value)
2. $this->assertSame([], array_values(array_intersect(array_keys($libelles), PermissionRegistry::PAIRES_DU_CABINET)), $type->value)
3. $this->assertSame($precises[$autorisation] ?? PermissionRegistry::libelles()[$autorisation], $libelle, $autorisation)
~~~~~
