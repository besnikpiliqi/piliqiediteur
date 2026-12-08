# `tests/Feature/Fichiers/ControleDesFichiersTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (21)
- **Objet** : Fichiers reçus et PDF produits par PILIQI.
- **Tests** : 21 ; **assertions** (développées dans les aides) : 172 ; sorts : adapter 2, garder 19

## `test_un_pdf_nomme_facture_bat_s_enregistre_sous_le_nom_facture_pdf`

- **Ligne** : 39
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_photo_de_facture_rangee_dans_un_pdf`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['facture.pdf', 'application/pdf'], [$controle->nom, $controle->type])
2. $this->assertSame('facture.bat', $controle->nomRecu)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_enregistre_est_nettoye_et_prend_l_extension_du_type_reel`

- **Ligne** : 70
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($attendu, NomDeFichier::nettoyer($nomRecu, $type))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nom_tres_long_est_borne_en_octets_sans_perdre_son_extension`

- **Ligne** : 81
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame(str_repeat('é', NomDeFichier::LONGUEUR_MAXIMALE_EN_OCTETS / 2).'.pdf', NomDeFichier::nettoyer(str_repeat('é', 300).'.pdf', 'application/pdf'))
2. $this->assertSame(str_repeat('発票', 33).'.pdf', NomDeFichier::nettoyer(str_repeat('発票', 80).'.pdf', 'application/pdf'), 'Coupé entre deux caractères de trois octets.')
3. $this->assertTrue(mb_check_encoding($nom, 'UTF-8'), $nomRecu)
4. $this->assertStringEndsWith('.jpg', $nom)
5. $this->assertLessThanOrEqual(NomDeFichier::LONGUEUR_MAXIMALE_EN_OCTETS + 4, strlen($nom))
6. $this->assertLessThanOrEqual(255, strlen($entreeDuZip), $nomRecu)
7. $this->assertLessThanOrEqual(NomDeFichier::LONGUEUR_MAXIMALE_EN_OCTETS, strlen(NomDeFichier::pourUnMessage($nomRecu)))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_piece_au_nom_d_ideogrammes_s_extrait_d_un_zip`

- **Ligne** : 102
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertTrue($archive->extractTo($dossier.'/extrait'))
2. $this->assertFileExists($dossier.'/extrait/'.$nom)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_en_tete_de_telechargement_porte_un_nom_ascii_et_le_nom_utf8`

- **Ligne** : 126
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('attachment; filename="Grossiste du Nord n812.pdf"; filename*=utf-8\'\'Grossiste%20du%20Nord%20n%C2%B0812.pdf', NomDeFichier::enPieceJointe('Grossiste du Nord n°812.pdf'))
2. $this->assertSame('attachment; filename=piece.pdf; filename*=utf-8\'\'pi%C3%A8ce.pdf', NomDeFichier::enPieceJointe('pièce.pdf'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_d_un_fichier_produit_garde_ses_points_et_perd_ses_caracteres_interdits`

- **Ligne** : 138
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame('Charges 2026 — MAISON FERRAND S.A.S.xlsx', NomDeFichier::dUnFichierProduit('Charges 2026 — MAISON FERRAND S.A.S', 'xlsx'))
2. $this->assertSame('Charges 2026 — A_B_C_D__ x.pdf', NomDeFichier::dUnFichierProduit("Charges 2026 — A/B\\C:D*?\u{202E} \t x", 'pdf'))
3. $this->assertSame('_CON.pdf', NomDeFichier::dUnFichierProduit('CON', 'pdf'))
4. $this->assertSame('fichier.pdf', NomDeFichier::dUnFichierProduit("\u{200B}", 'pdf'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pdf_qui_contient_du_code_actif_est_refuse_en_disant_pourquoi`

- **Ligne** : 183
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
2. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
3. $this->assertSame([RaisonDuRefus::PdfActif, $contenus], [$refus->raison, $refus->contenus])
4. $this->assertStringContainsString(RaisonDuRefus::COPIE_PROPRE, $refus->getMessage())
5. $this->assertTrue($refus->raison->estDeSecurite())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_d_un_flux_d_objets_ou_d_une_mise_a_jour_incrementale_se_voit`

- **Ligne** : 197
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Entrée à créer** : `tests/Feature/Fichiers/ControleDesFichiersTest` · `test_le_code_d_un_flux_d_objets_ou_d_une_mise_a_jour_incrementale_se_voit` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertStringNotContainsString('JavaScript', $compresse, 'Le code est bien caché dans un flux compressé.')
2. $this->assertSame([ContenuActif::JavaScript, ContenuActif::ActionAutomatique], $this->refus('compresse.pdf', $compresse)->contenus)
3. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
4. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
5. $this->assertSame([ContenuActif::JavaScript, ContenuActif::ActionAutomatique], $this->refus('ajoute.pdf', $ajoute)->contenus)
6. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
7. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
8. $this->assertSame([ContenuActif::JavaScript, ContenuActif::ActionAutomatique], $this->refus('efface.pdf', $efface)->contenus)
9. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
10. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
11. $this->assertSame('propre.pdf', $this->controler('propre.pdf', $propre)->nom)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_simple_destination_un_lien_et_une_facturx_sont_admis`

- **Ligne** : 217
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Entrée à créer** : `tests/Feature/Fichiers/ControleDesFichiersTest` · `test_une_simple_destination_un_lien_et_une_facturx_sont_admis` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertSame('application/pdf', $controle->type, $ouverture)
2. $this->assertSame($facturX, $this->controler('FA-812.pdf', $facturX)->contenu, 'Un PDF admis se conserve tel que reçu.')
3. $this->assertSame([ContenuActif::FichierJoint], $this->refus('zugferd.pdf', $this->facturX('<a/>', 'facture.xml'))->contenus, 'Seuls les noms normalisés de la Factur-X sont admis.')
4. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
5. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
6. $this->assertSame([ContenuActif::FichierJoint], $this->refus('zugferd.pdf', $this->facturX('<a/>', 'factur-x.xml', 'application#2Fpdf'))->contenus, 'Seul un XML est admis.')
7. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
8. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facturx_dont_le_xml_a_un_doctype_ou_une_entite_est_refusee`

- **Ligne** : 238
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Entrée à créer** : `tests/Feature/Fichiers/ControleDesFichiersTest` · `test_une_facturx_dont_le_xml_a_un_doctype_ou_une_entite_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame([ContenuActif::FichierJoint], $this->refus('facture.pdf', $this->facturX($xml))->contenus, $xml)
2. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
3. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pdf_chiffre_se_lit_sans_mot_de_passe_et_se_refuse_avec`

- **Ligne** : 254
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame('application/pdf', $this->controler('chiffre.pdf', $sansMotDePasse)->type)
2. $this->assertSame(RaisonDuRefus::PdfActif, $this->refus('chiffre-actif.pdf', $actif)->raison)
3. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
4. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
5. $this->assertSame(RaisonDuRefus::PdfProtege, $this->refus('protege.pdf', $avecMotDePasse)->raison)
6. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
7. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pdf_tronque_ou_suivi_d_un_autre_contenu_est_refuse`

- **Ligne** : 270
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertSame(RaisonDuRefus::PdfIllisible, $this->refus('tronque.pdf', substr(FichiersDeTest::pdf(), 0, 300))->raison)
2. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
3. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
4. $this->assertSame(RaisonDuRefus::PdfIllisible, $this->refus('suivi.pdf', FichiersDeTest::pdf()."MZ\x90\x00 un programme")->raison)
5. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
6. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
7. $this->assertSame(RaisonDuRefus::PdfIllisible, $this->refus('abime.pdf', str_replace('xref', 'xrfe', FichiersDeTest::pdf()))->raison)
8. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
9. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
10. $this->assertSame('application/pdf', $this->controler('blancs.pdf', FichiersDeTest::pdf()."\r\n\n ")->type, 'Des blancs après la fin restent du PDF.')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_contenu_glisse_apres_la_fin_ou_dans_une_mise_a_jour_est_refuse`

- **Ligne** : 285
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(RaisonDuRefus::PdfIllisible, $this->refus('facture.pdf', $contenu)->raison, $cas)
2. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
3. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vraie_mise_a_jour_incrementale_reste_admise`

- **Ligne** : 312
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Entrée à créer** : `tests/Feature/Fichiers/ControleDesFichiersTest` · `test_une_vraie_mise_a_jour_incrementale_reste_admise` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('application/pdf', $this->controler('facture.pdf', $contenu)->type, $cas)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_pdf_de_dizaines_de_milliers_d_objets_se_lit_ou_se_refuse_sans_epuiser_la_memoire`

- **Ligne** : 339
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->run([PHP_BINARY, '-d', 'memory_limit=128M', 'tests/Fixtures/controler-un-fichier.php', $chemin])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertLessThanOrEqual(ControleDesFichiers::TAILLE_MAXIMALE_EN_OCTETS, strlen($contenu))
2. $this->assertSame([0, $attendu], [$controle->exitCode(), $controle->output()], $controle->errorOutput())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_photo_est_reenregistree_sans_ses_metadonnees_ni_ses_donnees_ajoutees`

- **Ligne** : 364
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_photo_nettoyee_de_ses_metadonnees`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertSame('image/jpeg', $controle->type)
2. $this->assertStringNotContainsString('Exif', $controle->contenu)
3. $this->assertStringNotContainsString('PiliqiPhone', $controle->contenu)
4. $this->assertStringNotContainsString('<?php', $controle->contenu)
5. $this->assertStringNotContainsString('CREATOR', $controle->contenu, 'Pas même le commentaire que GD écrit d\'office.')
6. $this->assertSame([], array_values(array_intersect(FichiersDeTest::segmentsJpeg($controle->contenu), [0xE1, 0xED, 0xFE])), 'Ni EXIF, ni XMP, ni IPTC, ni commentaire.')
7. $this->assertSame(0xDA, FichiersDeTest::segmentsJpeg($controle->contenu)[array_key_last(FichiersDeTest::segmentsJpeg($controle->contenu))])
8. $this->assertStringEndsWith("\xFF\xD9", $controle->contenu)
9. $this->assertSame([hash('sha256', $recue), strlen($recue)], [$controle->empreinteRecue, $controle->tailleRecue])
10. $this->assertNotSame($controle->empreinteRecue, $controle->empreinte())
11. $this->assertSame([40, 30], array_slice((array) getimagesizefromstring($controle->contenu), 0, 2))
12. $this->assertSame('image/png', $png->type)
13. $this->assertStringNotContainsString('donnees cachees', $png->contenu)
14. $this->assertSame(['IHDR', 'pHYs', 'IDAT', 'IEND'], FichiersDeTest::morceauxPng($png->contenu), 'Aucun morceau de texte ni de métadonnées.')
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_orientation_de_l_appareil_est_appliquee`

- **Ligne** : 393
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_photo_nettoyee_de_ses_metadonnees`
- **Entrée à créer** : `tests/Feature/Fichiers/ControleDesFichiersTest` · `test_l_orientation_de_l_appareil_est_appliquee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([$largeur, $hauteur], array_slice((array) getimagesizefromstring($photo), 0, 2), "Orientation {$orientation}")
2. $this->assertSame('rouge', FichiersDeTest::couleur($photo, $x, $y), "Orientation {$orientation}")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_image_demesuree_ou_illisible_est_refusee`

- **Ligne** : 419
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Entrée à créer** : `tests/Feature/Fichiers/ControleDesFichiersTest` · `test_une_image_demesuree_ou_illisible_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (17) :

~~~~~
1. $this->assertSame(RaisonDuRefus::ImageTropGrande, $this->refus('bombe.png', FichiersDeTest::enTetePng(100000, 100000))->raison)
2. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
3. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
4. $this->assertSame(RaisonDuRefus::ImageTropGrande, $this->refus('bande.png', FichiersDeTest::enTetePng(20000, 2))->raison)
5. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
6. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
7. $this->assertSame(RaisonDuRefus::ImageIllisible, $this->refus('vide.png', FichiersDeTest::enTetePng(10, 10))->raison)
8. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
9. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
10. $this->assertSame(RaisonDuRefus::ImageIllisible, $this->refus('photo.jpg', "\xFF\xD8\xFF\xE0\x00\x10JFIF\x00 pas une photo")->raison)
11. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
12. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
13. $this->assertSame(RaisonDuRefus::ImageIllisible, $this->refus('abimee.png', substr_replace(FichiersDeTest::png(), str_repeat("\x00", 20), 45, 20))->raison)
14. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
15. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_autre_type_un_fichier_vide_ou_trop_gros_est_refuse`

- **Ligne** : 432
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (16) :

~~~~~
1. $this->assertSame(RaisonDuRefus::Type, $this->refus('facture.pdf', "MZ\x90\x00 un programme")->raison)
2. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
3. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
4. $this->assertSame(RaisonDuRefus::Type, $this->refus('page.html', '<html><body>%PDF-</body></html>')->raison)
5. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
6. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
7. $this->assertSame(RaisonDuRefus::Vide, $this->refus('vide.pdf', '')->raison)
8. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
9. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
10. $this->assertSame(RaisonDuRefus::TropGros, $this->refus('gros.pdf', str_repeat('x', ControleDesFichiers::TAILLE_MAXIMALE_EN_OCTETS + 1))->raison)
11. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
12. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
13. $this->assertFalse(RaisonDuRefus::Vide->estDeSecurite())
14. $this->assertTrue(RaisonDuRefus::Type->estDeSecurite())
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_antivirus_refuse_une_menace_et_un_antivirus_injoignable_refuse_le_depot`

- **Ligne** : 448
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_antivirus_au_depot_et_au_telechargement`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
2. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
3. $this->assertSame([RaisonDuRefus::Menace, AntivirusFactice::MENACE], [$menace->raison, $menace->menace])
4. $this->assertSame(RaisonDuRefus::Menace, $this->refus('facture.pdf', FichiersDeTest::pdf('x', '', ['<< /Length '.strlen($eicar)." >>\nstream\n{$eicar}\nendstream"]))->raison)
5. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
6. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
7. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
8. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
9. $this->assertSame(RaisonDuRefus::AntivirusInjoignable, $injoignable->raison)
10. $this->assertFalse($injoignable->raison->estDeSecurite())
11. $this->assertStringContainsString('réessayez dans quelques minutes', $injoignable->getMessage())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_api_recoit_une_erreur_422_qui_dit_la_raison`

- **Ligne** : 478
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame([$nom, hash('sha256', $contenu), strlen($contenu)], [$refus->nomRecu, $refus->empreinteRecue, $refus->tailleRecue]) ⟵ ControleDesFichiersTest::refus()
2. $this->fail("Le fichier « {$nom} » devait être refusé.") ⟵ ControleDesFichiersTest::refus()
3. $this->assertSame(422, $reponse?->getStatusCode())
4. $this->assertSame(['message' => $refus->getMessage(), 'raison' => 'pdf_actif'], $reponse->getData(true))
5. $this->assertStringContainsString('le lancement d\'un programme et une action automatique à l\'ouverture', $refus->getMessage())
6. $this->assertNull($refus->render(Request::create('/app')))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
