# `tests/Browser/Parcours/RangeesChoisiesTest.php`

- **Sort du fichier** : adapter
- **Module** : 26 (2)
- **Objet** : Écrans communs en navigateur (fenêtres, liens, retour à la liste, tableaux).
- **Tests** : 2 ; **assertions** (développées dans les aides) : 105 ; sorts : adapter 2

## « la rangée choisie, la rangée survolée et la ligne cochée se lisent bien, en clair et en sombre »

- **Ligne** : 296
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : with ; aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->responsable)`.
- **Geste** : `->hover()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (56) :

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
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ passerEnModeSombre() → Navigation::aller() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ passerEnModeSombre() → Navigation::attendreQue()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
19. expect($mesure)->toBeArray("« {$etiquette} » n'est dans aucune rangée visible.") ⟵ couleursDeLaRangee()
20. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
21. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
22. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
23. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
24. expect($mesure)->toBeArray("« {$etiquette} » n'est dans aucune rangée visible.") ⟵ rangeeLisible() → couleursDeLaRangee()
25. expect($couleurs['contraste'])->toBeGreaterThanOrEqual(4.5, "« {$etiquette} » ({$etat}) : texte {$couleurs['texte']} sur fond {$couleurs['fond']}, contraste {$couleurs['contraste']}.") ⟵ rangeeLisible()
26. expect($mesure)->toBeArray("« {$etiquette} » n'est dans aucune rangée visible.") ⟵ rangeeLisible() → couleursDeLaRangee()
27. expect($couleurs['contraste'])->toBeGreaterThanOrEqual(4.5, "« {$etiquette} » ({$etat}) : texte {$couleurs['texte']} sur fond {$couleurs['fond']}, contraste {$couleurs['contraste']}.") ⟵ rangeeLisible()
28. expect($fonds['rangee'])->toBe($fonds['teinte'], "La rangée de « {$etiquette} » ({$etat}) n'a pas la teinte de la couleur principale du panneau.") ⟵ rangeeTeintee()
29. expect($choisie['fond'])->not->toBe($avant['fond'], 'La rangée choisie garde le fond d\'une rangée qui ne l\'est pas.') ->and($choisie['fond'])->not->toBe(couleursDeLaRangee($onglet, 'Savon au lait')['fond'])
30. expect($mesure)->toBeArray("« {$etiquette} » n'est dans aucune rangée visible.") ⟵ couleursDeLaRangee()
31. expect(rangeeLisible($onglet, 'Bougie parfumée', 'choisie et survolée')['fond'])->toBe($choisie['fond'])
32. expect($mesure)->toBeArray("« {$etiquette} » n'est dans aucune rangée visible.") ⟵ rangeeLisible() → couleursDeLaRangee()
33. expect($couleurs['contraste'])->toBeGreaterThanOrEqual(4.5, "« {$etiquette} » ({$etat}) : texte {$couleurs['texte']} sur fond {$couleurs['fond']}, contraste {$couleurs['contraste']}.") ⟵ rangeeLisible()
34. expect($fonds['rangee'])->toBe($fonds['teinte'], "La rangée de « {$etiquette} » ({$etat}) n'a pas la teinte de la couleur principale du panneau.") ⟵ rangeeTeintee()
35. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
36. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
37. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLaFenetre() → Navigation::geste()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
39. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
41. expect($mesure)->toBeArray("« {$etiquette} » n'est dans aucune rangée visible.") ⟵ rangeeLisible() → couleursDeLaRangee()
42. expect($couleurs['contraste'])->toBeGreaterThanOrEqual(4.5, "« {$etiquette} » ({$etat}) : texte {$couleurs['texte']} sur fond {$couleurs['fond']}, contraste {$couleurs['contraste']}.") ⟵ rangeeLisible()
43. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLaFenetre() → Navigation::geste()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
45. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
46. expect($mesure)->toBeArray("« {$etiquette} » n'est dans aucune rangée visible.") ⟵ couleursDeLaRangee()
47. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
49. expect($mesure)->toBeArray("« {$etiquette} » n'est dans aucune rangée visible.") ⟵ rangeeLisible() → couleursDeLaRangee()
50. expect($couleurs['contraste'])->toBeGreaterThanOrEqual(4.5, "« {$etiquette} » ({$etat}) : texte {$couleurs['texte']} sur fond {$couleurs['fond']}, contraste {$couleurs['contraste']}.") ⟵ rangeeLisible()
51. expect($fonds['rangee'])->toBe($fonds['teinte'], "La rangée de « {$etiquette} » ({$etat}) n'a pas la teinte de la couleur principale du panneau.") ⟵ rangeeTeintee()
52. expect($cochee['fond'])->not->toBe($libre['fond'], 'La ligne cochée garde le fond d\'une ligne qui ne l\'est pas.') ->and($cochee['fond'])->toBe($choisie['fond'])
53. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
54. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
55. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
56. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « chaque texte d’une rangée choisie se lit, stock épuisé et « À régulariser » compris ; le service coché aussi, pas les autorisations »

- **Ligne** : 340
- **Sort** : adapter
- **Module** : 26
- **Clé** : à reprendre par le module 26
- **Données de départ** : préparation : with ; aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->responsable)`.
- **Geste** : `app(TenantContext::class)` ; `->hover()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (49) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. expect($bougie->fresh()->stock_quantite)->toBe(-1)
5. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
6. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
7. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
8. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
9. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
10. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
11. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
12. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
13. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
14. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ passerEnModeSombre() → Navigation::aller() → Navigation::attendre()
17. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ passerEnModeSombre() → Navigation::attendreQue()
18. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
19. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
20. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
21. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
22. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
23. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
24. expect($mesures)->toBeArray("Aucun élément visible « {$css} » ne contient « {$contient} ».") ⟵ textesLisibles() → couleursDesTextes()
25. expect($mesure['contraste'])->toBeGreaterThanOrEqual(4.5, "« {$mesure['texte']} » ({$etat}) : texte {$mesure['couleur']} sur fond {$mesure['fond']}, contraste {$mesure['contraste']}.") ⟵ textesLisibles()
26. expect($textes)->toContain('× 1', 'BOUGIE', 'Bougie parfumée', 'À régulariser') ->and(array_filter($textes, fn (string $texte): bool => preg_match('/^[-−]\s?1$/u', $texte) === 1))->not->toBeEmpty()
27. expect($mesures)->toBeArray("Aucun élément visible « {$css} » ne contient « {$contient} ».") ⟵ textesLisibles() → couleursDesTextes()
28. expect($mesure['contraste'])->toBeGreaterThanOrEqual(4.5, "« {$mesure['texte']} » ({$etat}) : texte {$mesure['couleur']} sur fond {$mesure['fond']}, contraste {$mesure['contraste']}.") ⟵ textesLisibles()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLaFenetre() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
35. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
36. expect($fonds)->toBeArray("Aucun élément visible « {$css} » ne contient « {$contient} ».") ⟵ fondEtTeinteDe()
37. expect($fonds['element'])->toBe($fonds['teinte'], 'Le service coché n\'a pas la teinte de la couleur principale du panneau.') ->and(textesLisibles($onglet, $services, 'Emballage cadeau', 'service coché'))->toContain('Emballage cadeau')
38. expect($mesures)->toBeArray("Aucun élément visible « {$css} » ne contient « {$contient} ».") ⟵ textesLisibles() → couleursDesTextes()
39. expect($mesure['contraste'])->toBeGreaterThanOrEqual(4.5, "« {$mesure['texte']} » ({$etat}) : texte {$mesure['couleur']} sur fond {$mesure['fond']}, contraste {$mesure['contraste']}.") ⟵ textesLisibles()
40. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLaFenetre() → Navigation::geste()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
42. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
43. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
44. expect($fonds)->toBeArray("Aucun élément visible « {$css} » ne contient « {$contient} ».") ⟵ fondEtTeinteDe()
45. expect($fonds['element'])->not->toBe($fonds['teinte'], 'Une autorisation cochée a pris la teinte des rangées choisies.') ->and($fonds['element'])->toBe('rgba(0, 0, 0, 0)')
46. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
47. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
48. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
49. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
