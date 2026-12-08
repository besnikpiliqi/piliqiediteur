# `tests/Browser/Parcours/ArrondiDuPrixDeVenteTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (3)
- **Objet** : Produits, achats et stock en navigateur.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 180 ; sorts : adapter 3

## « le propriétaire coche l’arrondi du prix de vente, choisit l’euro le plus proche, l’essaie et l’enregistre »

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (60) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::aller() → Navigation::attendre()
5. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
6. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
7. $this->onglet->assertDontSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::nePasVoir()
8. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
9. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
13. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
14. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
15. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
16. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
17. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
18. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
19. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
20. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
21. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::remplir() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
26. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
27. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
28. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
29. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
30. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
31. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
32. expect([texteDeLArrondi($onglet, 'avant'), texteDeLArrondi($onglet, 'apres')])->toBe(['12,56 €', '13,00 €']) ⟵ arrondirLePrixDeVenteALEuro()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
35. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
36. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
37. expect($magasin->fresh()->bareme_prix_vente->arrondi)->toBe(ArrondiDuPrixDeVente::EuroLePlusProche) ⟵ arrondirLePrixDeVenteALEuro()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::aller() → Navigation::attendre()
39. expect($onglet->page()->evaluate('() => document.getElementById("data.formule-euro").checked'))->toBeTrue() ⟵ arrondirLePrixDeVenteALEuro()
40. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
42. $this->onglet->assertDontSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::nePasVoir()
43. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
44. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
45. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
46. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
47. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
49. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
50. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
51. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
52. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
53. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
54. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
55. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
56. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
57. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
58. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
59. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
60. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le responsable coche l’arrondi du prix de vente, choisit l’euro le plus proche, l’essaie et l’enregistre »

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->responsable)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (60) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::aller() → Navigation::attendre()
5. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
6. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
7. $this->onglet->assertDontSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::nePasVoir()
8. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
9. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
13. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
14. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
15. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
16. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
17. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
18. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
19. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
20. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
21. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::remplir() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
26. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
27. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
28. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
29. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
30. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
31. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
32. expect([texteDeLArrondi($onglet, 'avant'), texteDeLArrondi($onglet, 'apres')])->toBe(['12,56 €', '13,00 €']) ⟵ arrondirLePrixDeVenteALEuro()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
35. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
36. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
37. expect($magasin->fresh()->bareme_prix_vente->arrondi)->toBe(ArrondiDuPrixDeVente::EuroLePlusProche) ⟵ arrondirLePrixDeVenteALEuro()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::aller() → Navigation::attendre()
39. expect($onglet->page()->evaluate('() => document.getElementById("data.formule-euro").checked'))->toBeTrue() ⟵ arrondirLePrixDeVenteALEuro()
40. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
42. $this->onglet->assertDontSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::nePasVoir()
43. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
44. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
45. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
46. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
47. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
49. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
50. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
51. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
52. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
53. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
54. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
55. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
56. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
57. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
58. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
59. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
60. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « l’administrateur coche l’arrondi du prix de vente, choisit l’euro le plus proche, l’essaie et l’enregistre »

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->administrateur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (60) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::aller() → Navigation::attendre()
5. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
6. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
7. $this->onglet->assertDontSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::nePasVoir()
8. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
9. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
13. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
14. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
15. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
16. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
17. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
18. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
19. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
20. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
21. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::remplir() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
26. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
27. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
28. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
29. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
30. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
31. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
32. expect([texteDeLArrondi($onglet, 'avant'), texteDeLArrondi($onglet, 'apres')])->toBe(['12,56 €', '13,00 €']) ⟵ arrondirLePrixDeVenteALEuro()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
35. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
36. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
37. expect($magasin->fresh()->bareme_prix_vente->arrondi)->toBe(ArrondiDuPrixDeVente::EuroLePlusProche) ⟵ arrondirLePrixDeVenteALEuro()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::aller() → Navigation::attendre()
39. expect($onglet->page()->evaluate('() => document.getElementById("data.formule-euro").checked'))->toBeTrue() ⟵ arrondirLePrixDeVenteALEuro()
40. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ arrondirLePrixDeVenteALEuro() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
42. $this->onglet->assertDontSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::nePasVoir()
43. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
44. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
45. $this->onglet->assertSee($texte) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
46. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ arrondirLePrixDeVenteALEuro() → Navigation::voir()
47. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
49. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
50. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
51. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
52. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
53. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
54. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
55. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
56. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
57. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
58. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
59. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
60. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
