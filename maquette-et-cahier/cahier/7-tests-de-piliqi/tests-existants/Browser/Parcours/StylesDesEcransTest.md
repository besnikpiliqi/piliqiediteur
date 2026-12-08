# `tests/Browser/Parcours/StylesDesEcransTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (3)
- **Objet** : Écrans communs : styles, temps de réponse, gestes sans attente.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 71 ; sorts : adapter 3

## « chaque case du tableau des charges est un carré coloré de son état, en clair comme en sombre »

- **Ligne** : 57
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/ModesClairEtSombreTest` · `test_chaque_page_lisible_en_clair_et_en_sombre`
- **Données de départ** : préparation : beforeEach ; aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire, panneau: 'societe')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (24) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
5. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
6. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
7. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
8. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
9. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
13. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
14. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
15. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
16. expect(teinte($case['fond']))->toBe($couleur, $type.' ('.($sombre ? 'sombre' : 'clair').') : '.$case['fond']) ->and($case['largeur'])->toBeGreaterThanOrEqual(30.0) ->and($case['hauteur'])->toBeGreaterThanOrEqual(24.0)
17. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
18. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
21. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
22. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
23. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
24. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « les grilles à deux colonnes de « Télécharger les documents » et de la fiche d’un client du cabinet en ont deux sur un écran de 1 024 px »

- **Ligne** : 91
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/ModesClairEtSombreTest` · `test_chaque_page_lisible_en_clair_et_en_sombre`
- **Entrée à créer** : `tests/Browser/Parcours/StylesDesEcransTest` · `test_les_grilles_a_deux_colonnes_de_telecharger_les_documents_et_de_la_fiche_d_un_client_du_cabinet_en_ont_deux_sur_un_e` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : beforeEach ; aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire, panneau: 'societe')` ; `$this->seConnecter($societe->proprietaireDuCabinet, panneau: 'cabinet')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (30) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
5. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
6. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
7. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
8. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
9. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
13. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
14. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
19. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
24. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
26. expect([colonnesDeLaGrille($proprietaire, 'fieldset .grid'), colonnesDeLaGrille($cabinet, 'dl.grid')])->toBe([2, 2])
27. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
28. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
29. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
30. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « la grille à deux colonnes de « La société » de l’expert-comptable déclaré en a deux sur un écran de 1 024 px »

- **Ligne** : 106
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/ModesClairEtSombreTest` · `test_chaque_page_lisible_en_clair_et_en_sombre`
- **Entrée à créer** : `tests/Browser/Parcours/StylesDesEcransTest` · `test_la_grille_a_deux_colonnes_de_la_societe_de_l_expert_comptable_declare_en_a_deux_sur_un_ecran_de_1_024_px` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : beforeEach ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 08:00:00'))` ; `$this->travelTo(self::instantDuTest())` ; comptes : `$this->seConnecter($marc)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
3. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
4. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
5. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
6. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
7. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
8. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
9. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
10. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
12. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
13. expect(colonnesDeLaGrille($onglet, 'dl.grid'))->toBe(2)
14. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
15. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
