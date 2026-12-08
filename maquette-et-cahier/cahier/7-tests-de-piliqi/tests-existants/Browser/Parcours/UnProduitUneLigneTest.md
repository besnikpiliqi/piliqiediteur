# `tests/Browser/Parcours/UnProduitUneLigneTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (15)
- **Objet** : Ventes, encaissements, caisse et documents en navigateur.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 810 ; sorts : adapter 15

## « à la caisse, le vendeur clique deux fois sur un produit, le choisit de nouveau par le tableau puis par la douchette : une seule ligne, dont la quantité monte, qu’il encaisse »

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->vendeur)`.
- **Geste** : `->press('Enter')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (60) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
20. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
24. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
28. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
29. expect(quantitesDesLignes($onglet))->toBe(['2'])
30. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
31. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
32. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
33. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
34. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
35. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
36. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
37. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
38. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
39. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
40. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
41. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
42. expect(quantitesDesLignes($onglet))->toBe(['3'])
43. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
45. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
47. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
48. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
49. expect(quantitesDesLignes($onglet))->toBe(['4'])
50. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
51. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
52. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
53. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
54. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
55. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
56. expect($ticket->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite])->all())->toBe([['Bougie parfumée', 4]]) ->and((string) $ticket->total_ttc)->toBe('72.00')
57. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
58. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
59. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
60. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur une facture, le responsable choisit de nouveau un produit de sa ligne remisée, dont la quantité monte avec sa remise ; le vendeur sans l’autorisation des remises est refusé avec la raison »

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->responsable)` ; `$this->seConnecter($vendeur)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (74) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
24. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
33. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
34. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
35. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
36. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
37. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
38. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
39. expect(quantitesDesLignes($onglet))->toBe(['2']) ->and($onglet->element('[id*=".lignes."][id$=".remise_pourcentage"]')->inputValue())->toBe('10')
40. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
42. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
43. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
44. expect($brouillon->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite, (string) $ligne->remise_pourcentage])->all())->toBe([['Savon au lait', 2, '10.00']])
45. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
47. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
49. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
50. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
51. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
52. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
53. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
54. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
55. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
56. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
57. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
58. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
59. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
60. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
61. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
62. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
63. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
64. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
65. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
66. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
67. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
68. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
69. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
70. expect(quantitesDesLignes($onglet))->toBe(['2'])
71. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
72. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
73. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
74. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur un devis, le vendeur coche deux fois « Emballage cadeau » par « Ajouter un service » : une seule ligne, de deux »

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->vendeur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (29) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
21. expect(quantitesDesLignes($onglet))->toBe([(string) $fois])
22. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
23. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
24. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
25. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
26. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
27. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
28. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
29. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur une facture d’achat, le responsable ajoute de nouveau un produit, dont la ligne compte la quantité totale au prix moyen, et « Modifier » une autre ligne ne lui prend pas ce produit »

- **Ligne** : 162
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->responsable)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (102) :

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
15. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
16. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
17. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
18. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
19. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
20. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
21. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
26. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
35. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
36. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
37. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
39. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
40. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
41. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
42. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
43. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
44. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
45. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
46. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
47. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
48. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
49. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
50. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
51. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
52. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
53. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
54. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
55. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
56. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
57. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
58. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
59. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
60. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
61. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
62. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
63. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
64. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
65. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
66. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
67. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
68. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
69. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
70. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
71. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
72. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
73. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
74. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
75. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
76. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
77. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
78. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
79. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
80. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
81. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
82. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
83. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
84. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
85. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
86. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
87. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
88. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
89. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
90. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
91. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
92. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLaFenetre() → Navigation::geste()
93. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
94. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
95. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
96. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
97. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
98. expect($achat->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite, (string) $ligne->prix_unitaire_ht, (string) $ligne->montant_ht])->all()) ->toBe([['Bougie parfumée', 12, '3.333333', '40.00'], ['Savon au lait', 5, '2.00', '10.00']])
99. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
100. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
101. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
102. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur un inventaire d’ouverture, le propriétaire choisit sur une seconde ligne un produit déjà inventorié : il rejoint sa ligne, dont la quantité monte »

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire)`.
- **Geste** : `app(TenantContext::class)` ; `->type('Tasse')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (45) :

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
15. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
16. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
17. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
18. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
19. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
20. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
21. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
26. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
27. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
28. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
29. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
30. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
31. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
32. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
33. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
34. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
35. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
36. expect(quantitesDesLignes($onglet))->toBe(['5'])
37. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
39. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
41. expect($inventaire->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite, (string) $ligne->cout_unitaire_ht])->all())->toBe([['Tasse en grès', 5, '3.25']])
42. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
43. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
44. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
45. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur un devis du magasin, le propriétaire choisit deux fois le même produit : une seule ligne, dont la quantité monte, et le devis s’enregistre »

- **Ligne** : 222
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (46) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
24. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
35. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
36. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
37. expect(quantitesDesLignes($onglet))->toBe(['2'])
38. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
39. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
40. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
42. expect($devis->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite])->all())->toBe([['Savon au lait', 2]])
43. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
44. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
45. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
46. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le vendeur et le responsable ajoutent un produit sur une facture, le reprennent, puis retirent sa ligne par la corbeille »

- **Ligne** : 237
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : with ; aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->{$compte})`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (41) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
20. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
24. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
28. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
33. expect(quantitesDesLignes($onglet))->toBe(['2', '1'])
34. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
35. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
36. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
37. expect(quantitesDesLignes($onglet))->toBe(['1']) ->and($onglet->element('[id*=".lignes."][id$=".description"]')->inputValue())->toBe('Bougie parfumée')
38. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
39. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
40. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
41. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « l’administrateur autorisé à vendre choisit de nouveau un produit à la caisse, qu’il encaisse, puis sur une facture : une seule ligne chaque fois »

- **Ligne** : 256
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->administrateurVendeur)`.
- **Geste** : `->press('Enter')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (68) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
20. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
24. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
28. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
33. expect(quantitesDesLignes($onglet))->toBe(['2'])
34. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
35. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
36. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
37. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
38. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
39. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
41. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste()
42. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
43. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
45. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
47. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
49. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
50. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
51. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
52. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
53. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
54. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
55. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
56. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
57. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
58. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
59. expect(quantitesDesLignes($onglet))->toBe(['2'])
60. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
61. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
62. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
63. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
64. expect($facture->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite])->all())->toBe([['Bougie parfumée', 2]])
65. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
66. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
67. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
68. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « à la caisse, le vendeur coche deux fois « Emballage cadeau » : une seule ligne, de deux, qu’il encaisse »

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->vendeur)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (40) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste()
24. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
28. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
29. expect(quantitesDesLignes($onglet))->toBe(['2'])
30. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
31. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
32. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
33. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
34. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
35. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
36. expect($ticket->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite])->all())->toBe([['Emballage cadeau', 2]])
37. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
38. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
39. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
40. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur une facture, le responsable coche deux fois « Réparation », sans prix de référence, et saisit le même prix sur les deux lignes : elles se réunissent dès le prix saisi »

- **Ligne** : 295
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->responsable)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (65) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
24. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
35. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste()
36. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
37. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
39. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
41. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste()
42. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
43. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cocherLeService() → Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
45. expect(quantitesDesLignes($onglet))->toBe(['2', '1', '1'])
46. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
47. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
48. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ quitterLeChamp() → Navigation::geste()
49. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ quitterLeChamp() → Navigation::geste() → Navigation::attendre()
50. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
51. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
52. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ quitterLeChamp() → Navigation::geste()
53. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ quitterLeChamp() → Navigation::geste() → Navigation::attendre()
54. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
55. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
56. expect(quantitesDesLignes($onglet))->toBe(['2', '2'])
57. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
58. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
59. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
60. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
61. expect($facture->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite, (string) $ligne->prix_unitaire_ttc])->all()) ->toBe([['Emballage cadeau', 2, '5.00'], ['Réparation', 2, '60.00']])
62. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
63. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
64. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
65. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le vendeur coche un service dont la ligne est remisée : refusé avec la raison, la fenêtre garde ses cases, il décoche ce service et ajoute l’autre »

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service (auPrixDe)` ; aides : `societeComplete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAction::class)` ; `->handle($societe->responsable, Client::query()->where('nom', 'Hôtel des Pins')->sole(), [ ['service_id' => Service::query()->where('nom', 'Emballage…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (35) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
24. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
25. expect($onglet->fenetreOuverte())->toBeTrue() ->and($onglet->element($service('Livraison').' input')->isChecked())->toBeTrue() ->and(quantitesDesLignes($onglet))->toBe(['1'])
26. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
27. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
28. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
29. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
30. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
31. expect(quantitesDesLignes($onglet))->toBe(['1', '1'])
32. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
33. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
34. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
35. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le vendeur sans l’autorisation des remises choisit dans le tableau un produit dont la ligne est remisée : refusé, la sélection reste, il retire ce produit et ajoute le reste »

- **Ligne** : 348
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($vendeur)`.
- **Geste** : `app(TenantContext::class)` ; `app(CreerFactureAction::class)` ; `->handle($societe->responsable, Client::query()->where('nom', 'Hôtel des Pins')->sole(), [ ['produit_id' => Produit::query()->where('nom', 'Savon au …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (43) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
20. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
24. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
29. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
30. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
31. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
33. expect($onglet->fenetreOuverte())->toBeTrue() ->and(quantitesDesLignes($onglet))->toBe(['1'])
34. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
35. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
36. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
37. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
38. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
39. expect(quantitesDesLignes($onglet))->toBe(['1', '2']) ->and($onglet->fenetreOuverte())->toBeFalse()
40. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
41. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
42. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
43. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur une facture, le vendeur choisit de nouveau un produit dont la fiche a changé de prix depuis sa ligne : la ligne reprend le prix du catalogue et sa quantité monte »

- **Ligne** : 373
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->vendeur)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (46) :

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
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirLeClient() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
24. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → cliquerSurLaRangee() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ ajouterParLeTableau() → Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ ajouterParLeTableau() → Navigation::voir()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ ajouterParLeTableau() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
35. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
36. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
37. expect(quantitesDesLignes($onglet))->toBe(['2'])
38. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
39. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
40. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
42. expect($facture->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite, (string) $ligne->prix_unitaire_ttc])->all())->toBe([['Savon au lait', 2, '7.20']])
43. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
44. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
45. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
46. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur une facture d’achat, le propriétaire corrige le prix de vente sur la première ligne, ajoute de nouveau le produit offert : la ligne réunie garde sa correction au prix moyen »

- **Ligne** : 389
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (71) :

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
15. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
16. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
17. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
18. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
19. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
20. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
21. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
26. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
35. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
36. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
37. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
39. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
41. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
42. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
43. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
45. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
46. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
47. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
48. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
49. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
50. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
51. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
52. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
53. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
54. expect($onglet->element(Navigation::FENETRE.' >> '.Navigation::champ('Prix de vente TTC'))->inputValue())->toBe('21.00')
55. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
56. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
57. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplir() → Navigation::geste()
58. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplir() → Navigation::geste() → Navigation::attendre()
59. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
60. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
61. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
62. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
63. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
64. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
65. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
66. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
67. expect($achat->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite, (string) $ligne->prix_unitaire_ht])->all())->toBe([['Bougie parfumée', 12, '3.333333']]) ->and(app(TenantContext::class)->runAs($societe->magasin, fn (): string => (string) Produit::query()->where('nom', 'Bougie parfumée')->value('prix_vente_ttc')))->toBe('21.00')
68. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
69. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
70. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
71. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « sur un inventaire d’ouverture, un responsable choisit sur une seconde ligne un produit déjà inventorié : il rejoint sa ligne, dont la quantité monte »

- **Ligne** : 418
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `societeComplete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($responsable)`.
- **Geste** : `app(TenantContext::class)` ; `->type('Tasse')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (45) :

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
15. Assert::assertIsString($id, "Aucun champ visible n'a l'étiquette « {$etiquette} ».") ⟵ Navigation::choisirDansLaListe()
16. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste()
17. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
18. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
19. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
20. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::choisirDansLaListe() → Navigation::geste()
21. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::choisirDansLaListe() → Navigation::geste() → Navigation::attendre()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::remplirLaLigne() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::remplirLaLigne() → Navigation::geste() → Navigation::attendre()
26. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
27. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
28. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
29. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
30. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
31. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
32. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
33. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
34. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
35. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
36. expect(quantitesDesLignes($onglet))->toBe(['7'])
37. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::soumettre() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
39. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreLaPage() → Navigation::attendreQue()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendreLaPage() → Navigation::attendre()
41. expect($inventaire->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite, (string) $ligne->cout_unitaire_ht])->all())->toBe([['Tasse en grès', 7, '3.25']])
42. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
43. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
44. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
45. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
