# `tests/Browser/Balayage/ContrasteDeLaCarteEcartDesPrixDAchatTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (2)
- **Objet** : Contraste de chaque page en clair et en sombre.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 87 ; sorts : adapter 2

## « la carte « Écart des prix d’achat » se lit en clair et en sombre dans ses deux affichages, ses tableaux ouverts »

- **Ligne** : 108
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/ModesClairEtSombreTest` · `test_chaque_page_lisible_en_clair_et_en_sombre`
- **Données de départ** : aides : `societeComplete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire, panneau: 'societe')`.
- **Geste** : `->click()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (57) :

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
14. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
17. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
23. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
24. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
31. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
32. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
33. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
34. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
35. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
36. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
37. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
38. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
39. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
41. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
42. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
43. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
44. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
45. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
46. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
47. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
48. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
49. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
50. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
51. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
52. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
53. expect($defauts)->toBe([], 'Sous le contraste AA :'.PHP_EOL.implode(PHP_EOL, $defauts))
54. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
55. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
56. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
57. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le contrôle du dessin relève une graduation, une barre et un cadre trop pâles, et rien sur la carte telle qu’elle est »

- **Ligne** : 148
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/ModesClairEtSombreTest` · `test_chaque_page_lisible_en_clair_et_en_sombre`
- **Données de départ** : aides : `societeComplete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire, panneau: 'societe')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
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
14. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
17. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
23. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
24. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
25. expect(defautsDuDessinDeLEcart($onglet))->toBe([], "carte telle qu'elle est ({$mode})")
26. expect($trouves)->toContain('texte « 0 € » du dessin', 'barre var(--plus)', 'ligne du zéro', 'cadre du mois choisi', 'carré de la légende legende-plus')
27. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
28. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
29. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
30. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
