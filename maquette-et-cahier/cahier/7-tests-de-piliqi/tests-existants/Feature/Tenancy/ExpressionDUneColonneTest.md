# `tests/Feature/Tenancy/ExpressionDUneColonneTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Outils techniques communs.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 7 ; sorts : garder 2

## `test_chaque_marque_devient_la_colonne_protegee_par_la_grammaire`

- **Ligne** : 17
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Tenancy/ContournementsTest` · `test_chaque_contournement_est_une_lecture_permise`
- **Entrée à créer** : `tests/Feature/Tenancy/ExpressionDUneColonneTest` · `test_chaque_marque_devient_la_colonne_protegee_par_la_grammaire` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ExpressionDUneColonne('lower('.ExpressionDUneColonne::COLONNE.') || '.ExpressionDUneColonne::COLONNE, 'clients.nom'))` ; `(new ExpressionDUneColonne(ExpressionDUneColonne::COLONNE.' is null', 'nom"; drop table clients; --'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('lower("clients"."nom") || "clients"."nom"', (new ExpressionDUneColonne('lower('.ExpressionDUneColonne::COLONNE.') || '.ExpressionDUneColonne::COLONNE, 'clients.nom'))->getValue($grammaire))
2. $this->assertSame('"nom""; drop table clients; --" is null', (new ExpressionDUneColonne(ExpressionDUneColonne::COLONNE.' is null', 'nom"; drop table clients; --'))->getValue($grammaire))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_constructeur_de_requetes_l_execute_comme_toute_expression`

- **Ligne** : 25
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Tenancy/ContournementsTest` · `test_chaque_contournement_est_une_lecture_permise`
- **Entrée à créer** : `tests/Feature/Tenancy/ExpressionDUneColonneTest` · `test_le_constructeur_de_requetes_l_execute_comme_toute_expression` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ExpressionDUneColonne('lower('.ExpressionDUneColonne::COLONNE.')', 't.nom'), 'pain')` ; `(new ExpressionDUneColonne(ExpressionDUneColonne::COLONNE.' collate "C"', 't.nom'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['PAIN', 'Pain'], $noms)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
