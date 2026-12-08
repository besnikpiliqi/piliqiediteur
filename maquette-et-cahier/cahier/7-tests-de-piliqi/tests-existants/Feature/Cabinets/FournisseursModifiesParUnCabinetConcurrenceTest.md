# `tests/Feature/Cabinets/FournisseursModifiesParUnCabinetConcurrenceTest.php`

- **Sort du fichier** : retirer
- **Module** : 14 (3)
- **Objet** : Ce que le lien ouvre au cabinet chez son client.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 45 ; sorts : retirer 3

## `test_la_case_retiree_pendant_que_la_modification_attend_la_refuse_sans_rien_ecrire`

- **Ligne** : 130
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($lyonId))` ; `app(ModifierUneFicheAction::class)` ; `->handle(User::query()->findOrFail($compteId), Fournisseur::query()->findOrFail($ficheId), $lue, ['telephone' => '0400000000'])` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($monde['proprietaire'], LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId), $monde['restantes'], null)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client »).
- **Ce que les assertions deviennent** : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre()
8. $this->assertFalse($resultat->successful())
9. $this->assertStringContainsString('AuthorizationException', $resultat->errorOutput())
10. $this->assertStringContainsString(LecteurDesDroits::REFUS, $resultat->errorOutput())
11. $this->assertSame(['0100000000', 0], $this->etatDeLaFiche($ficheId))
12. $this->assertNotContains(PermissionRegistry::FOURNISSEUR_UPDATE, LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId)->autorisations())
13. $this->assertNotEmpty($this->entreesDAudit($monde['lyon']->societe, ActionAuditee::AutorisationsDuCabinetModifiees))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_lien_termine_pendant_que_la_modification_attend_la_refuse_sans_rien_ecrire`

- **Ligne** : 158
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::query()->findOrFail($lyonId))` ; `app(ModifierUneFicheAction::class)` ; `->handle(User::query()->findOrFail($compteId), Fournisseur::query()->findOrFail($ficheId), $lue, ['telephone' => '0400000000'])` ; `app(MettreFinAuLienAction::class)` ; `->handle($monde['proprietaire'], LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId))`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client »).
- **Ce que les assertions deviennent** : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre()
8. $this->assertFalse($resultat->successful())
9. $this->assertStringContainsString('AuthorizationException', $resultat->errorOutput())
10. $this->assertStringContainsString(LecteurDesDroits::REFUS, $resultat->errorOutput())
11. $this->assertSame(['0100000000', 0], $this->etatDeLaFiche($ficheId))
12. $this->assertSame(EtatDuLien::Termine, LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId)->etat)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modification_qui_tient_le_compte_passe_avant_le_retrait_de_la_case`

- **Ligne** : 188
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CABINET`, `EXPERT`.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId), $restantes, null)` ; `app(TenantContext::class)` ; `app(ModifierUneFicheAction::class)` ; `->handle($monde['compte'], Fournisseur::query()->findOrFail($ficheId), $monde['lue'], ['telephone' => '0400000000'])`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client »).
- **Ce que les assertions deviennent** : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::monde() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertTrue($this->attendre($concurrente)->successful())
6. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre()
7. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
8. $this->fail($erreur->getMessage()) ⟵ FournisseursModifiesParUnCabinetConcurrenceTest::attendre()
9. $this->assertInstanceOf(Fournisseur::class, $modifiee)
10. $this->assertSame(['0400000000', 1], $this->etatDeLaFiche($ficheId))
11. $this->assertNotContains(PermissionRegistry::FOURNISSEUR_UPDATE, LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId)->autorisations())
12. $this->assertNotNull($retrait)
13. $this->assertSame((int) $monde['compte']->getKey(), (int) $modification->auteur_id)
14. $this->assertLessThan((int) $retrait->id, (int) $modification->id)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
