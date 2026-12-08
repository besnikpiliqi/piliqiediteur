# `tests/Feature/Filament/TableauxDesFichesTest.php`

- **Sort du fichier** : adapter
- **Module** : 19 (5)
- **Objet** : Écrans communs (fenêtres de sélection, liens, tableaux des fiches).
- **Tests** : 5 ; **assertions** (développées dans les aides) : 37 ; sorts : adapter 5

## `test_une_valeur_chiffree_nulle_s_ecrit_d_un_tiret_et_un_taux_de_zero_reste`

- **Ligne** : 36
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertTrue(TableauEntry::estNulle($nulle), var_export($nulle, true))
2. $this->assertFalse(TableauEntry::estNulle($valeur), var_export($valeur, true))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_encaissements_de_la_cloture_sont_un_seul_tableau_au_modele_d`

- **Ligne** : 47
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewClotureCaisse::class, ['record' => $this->journeeDUnPaiementParCarte()->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TableauxDesFichesTest::journeeDUnPaiementParCarte() → TestCase::ouvrirUneSociete()
2. $this->assertSame(1, substr_count($html, '>Mode de paiement</th>'))
3. $this->assertSame([['', ['Mode de paiement', 'Paiements', 'Contre-passations', 'Montant encaissé']], ['piliqi-ligne-nulle', ['Espèces', '–', '–', '–']], ['', ['Carte bancaire', '1', '–', '32,30 €']], ['piliqi-ligne-nulle', ['Chèque', '–', '–', '–']], ['piliqi-ligne-nulle', ['Virement', '–', '–', '–']], ['piliqi-ligne-nulle', ['Prélèvement', '–', '–', '–']], ['piliqi-total', ['Total encaissé', '1', '–', '32,30 €']], ['piliqi-information', ['Crédit d\'avoir utilisé (n\'entre pas dans les encaissements)', '–']],], self::lignesDuTableau($html, 'Mode de paiement'))
4. self::assertNotFalse($tableaux) ⟵ TableauxDesFichesTest::lignesDuTableau()
5. self::assertSame(1, $tableaux->length) ⟵ TableauxDesFichesTest::lignesDuTableau()
6. self::assertInstanceOf(DOMElement::class, $ligne) ⟵ TableauxDesFichesTest::lignesDuTableau()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_ventes_et_avoirs_de_la_cloture_finissent_par_leur_net_puis_les_informations_en_gris`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewClotureCaisse::class, ['record' => $this->journeeDUnPaiementParCarte()->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TableauxDesFichesTest::journeeDUnPaiementParCarte() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['', ['Rubrique', 'Nombre', 'Total HT', 'TVA', 'Total TTC']], ['', ['Ventes aux particuliers (tickets)', '1', '26,92 €', '5,38 €', '32,30 €']], ['', ["\u{2003}dont TVA à 20 %", '', '26,92 €', '5,38 €', '32,30 €']], ['piliqi-ligne-nulle', ['Avoirs sur des tickets', '–', '–', '–', '–']], ['piliqi-total', ['Net des ventes aux particuliers (base de l\'e-reporting)', '26,92 €', '5,38 €', '32,30 €']], ['piliqi-information', ['Factures aux professionnels (pour information)', '–', '–', '–', '–']], ['piliqi-information', ['Avoirs aux professionnels (pour information)', '–', '–', '–', '–']],], self::lignesDuTableau($html, 'Rubrique'))
3. self::assertNotFalse($tableaux) ⟵ TableauxDesFichesTest::lignesDuTableau()
4. self::assertSame(1, $tableaux->length) ⟵ TableauxDesFichesTest::lignesDuTableau()
5. self::assertInstanceOf(DOMElement::class, $ligne) ⟵ TableauxDesFichesTest::lignesDuTableau()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_de_zero_reste_ecrit_0_pour_cent_sur_la_fiche_d_un_document`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TableauxDesFichesTest::ticketDUnLivreAZeroEtDUnSavonAVingt() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['', ['Description', 'Quantité', 'PU HT', 'PU TTC', 'Taux TVA', 'Total HT', 'TVA', 'Total TTC']], ['', ['Livre', '1', '10,00 €', '10,00 €', '0 %', "10,00\u{00A0}€", '–', "10,00\u{00A0}€"]], ['', ['Savon', '1', '8,32 €', '9,99 €', '20 %', "8,32\u{00A0}€", "1,67\u{00A0}€", "9,99\u{00A0}€"]],], self::lignesDuTableau($html, 'Description'))
3. self::assertNotFalse($tableaux) ⟵ TableauxDesFichesTest::lignesDuTableau()
4. self::assertSame(1, $tableaux->length) ⟵ TableauxDesFichesTest::lignesDuTableau()
5. self::assertInstanceOf(DOMElement::class, $ligne) ⟵ TableauxDesFichesTest::lignesDuTableau()
6. $this->assertSame([['', ['Taux', 'Base HT', 'TVA', 'Total TTC']], ['', ['20 %', "8,32\u{00A0}€", "1,67\u{00A0}€", "9,99\u{00A0}€"]], ['', ['0 %', "10,00\u{00A0}€", '–', "10,00\u{00A0}€"]],], self::lignesDuTableau($html, 'Taux'))
7. self::assertNotFalse($tableaux) ⟵ TableauxDesFichesTest::lignesDuTableau()
8. self::assertSame(1, $tableaux->length) ⟵ TableauxDesFichesTest::lignesDuTableau()
9. self::assertInstanceOf(DOMElement::class, $ligne) ⟵ TableauxDesFichesTest::lignesDuTableau()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_de_zero_reste_ecrit_0_pour_cent_dans_la_tva_par_taux_de_la_cloture`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CloturerCaisseAction::class)` ; `->handle(self::auteur(), $ticket->magasin, Calendrier::deParis()->aujourdhui())` ; `Livewire::test(ViewClotureCaisse::class, ['record' => $cloture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TableauxDesFichesTest::ticketDUnLivreAZeroEtDUnSavonAVingt() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['', ['Taux', 'Base HT', 'TVA', 'Total TTC']], ['', ['20 %', "8,32\u{00A0}€", "1,67\u{00A0}€", "9,99\u{00A0}€"]], ['', ['0 %', "10,00\u{00A0}€", '–', "10,00\u{00A0}€"]],], self::lignesDuTableau($html, 'Taux'))
3. self::assertNotFalse($tableaux) ⟵ TableauxDesFichesTest::lignesDuTableau()
4. self::assertSame(1, $tableaux->length) ⟵ TableauxDesFichesTest::lignesDuTableau()
5. self::assertInstanceOf(DOMElement::class, $ligne) ⟵ TableauxDesFichesTest::lignesDuTableau()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
