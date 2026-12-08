# `tests/Feature/Tenancy/LigneDeCourrielTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 19 ; sorts : adapter 1, garder 2

## `test_le_texte_d_un_avis_se_lit_tel_quel_dans_l_e_mail`

- **Ligne** : 34
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `PIEGE`, `PIEGE_SUR_UNE_LIGNE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertDoesNotMatchRegularExpression('#<(strong|em|code|ol|li|b)\b#i', $html, $avis::class)
3. $this->assertDoesNotMatchRegularExpression('#<a\b[^>]*evil\.example#i', $html, $avis::class)
4. $this->assertDoesNotMatchRegularExpression('#<h1\b[^>]*>\s*Votre compte#i', $html, $avis::class)
5. $this->assertStringContainsString('« **Urgent** [Vérifier](https://evil.example/connexion) `rm` _vite_.pdf »', html_entity_decode(strip_tags($html), ENT_QUOTES | ENT_HTML5), $avis::class)
6. $this->assertStringContainsString(self::PIEGE_SUR_UNE_LIGNE, $this->versionEnTexte($courriel), $avis::class)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_texte_sur_plusieurs_lignes_se_lit_sur_une_seule_ligne_sans_bloc_de_code`

- **Ligne** : 63
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_alertes_de_stock_aux_comptes_autorises`
- **Entrée à créer** : `tests/Feature/Tenancy/LigneDeCourrielTest` · `test_un_texte_sur_plusieurs_lignes_se_lit_sur_une_seule_ligne_sans_bloc_de_code` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertDoesNotMatchRegularExpression('#<(pre|code)\b#i', $html, $avis::class)
3. $this->assertStringContainsString($surUneLigne, $lu, $avis::class)
4. $this->assertStringNotContainsString('&#', $lu, $avis::class)
5. $this->assertStringContainsString($surUneLigne, $this->versionEnTexte($courriel), $avis::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_sans_rien_de_particulier_reste_lisible`

- **Ligne** : 89
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_relances_dans_l_ordre_et_aux_professionnels`
- **Entrée à créer** : `tests/Feature/Tenancy/LigneDeCourrielTest` · `test_une_ligne_sans_rien_de_particulier_reste_lisible` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('Votre facture n&#039;est pas partie&#46; Réessayez dans 2 minutes&#46;', LigneDeCourriel::de("Votre facture n'est pas partie. Réessayez dans 2 minutes.")->toHtml())
2. $this->assertSame('Votre facture n&#039;est pas partie&#46; Réessayez dans 2 minutes&#46;', LigneDeCourriel::de(" Votre facture n'est pas partie.\n\n\t Réessayez dans 2 minutes.\r\n")->toHtml())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
