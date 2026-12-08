# `tests/Browser/Parcours/CartesDesNotificationsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (7)
- **Objet** : Notifications et noms piégés en navigateur.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 319 ; sorts : adapter 7

## « le vendeur voit glisser la carte de chaque notification arrivée, la ferme, et ouvre la fiche par son bouton »

- **Ligne** : 327
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->call($this, $equipe->vendeur, 'app', fn (string $titre, ?string $url): Notification => new AvisDeLEquipe($equipe->societe, $titre, 'Le texte de la …`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (52) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
5. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
6. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
7. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
8. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
9. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
13. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
14. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::fermerLesAvis() → Navigation::geste()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::fermerLesAvis() → Navigation::geste() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
17. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
18. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
21. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
22. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
23. expect(placeDeLaCarte($onglet))->toBe(['sousLaBarre' => true, 'aDroite' => true, 'annoncee' => true, 'boutons' => ['Voir']]) ⟵ $parcoursDesCartes()
24. expect(pastilleDeLaCloche($onglet))->toBe((string) $compte->unreadNotifications()->count()) ⟵ $parcoursDesCartes()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
28. expect(DatabaseNotification::query()->findOrFail($nouvelle->getKey())->getAttributes())->toBe($nouvelle->getAttributes()) ->and(pastilleDeLaCloche($onglet))->toBe((string) $compte->unreadNotifications()->count()) ⟵ $parcoursDesCartes()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::fermerLaFenetre() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
35. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
36. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
37. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
38. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
39. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
40. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreLaPage() → Navigation::attendreQue()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::attendreLaPage() → Navigation::attendre()
42. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
43. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
44. expect($aOuvrir->fresh()?->read_at)->not->toBeNull() ->and($nouvelle->fresh()?->read_at)->toBeNull() ⟵ $parcoursDesCartes()
45. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
47. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
49. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
50. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
51. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
52. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « la responsable voit glisser la carte de chaque notification arrivée, la ferme, et ouvre la fiche par son bouton »

- **Ligne** : 334
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->call($this, $equipe->responsable, 'app', fn (string $titre, ?string $url): Notification => new AvisDeLEquipe($equipe->societe, $titre, 'Le texte de…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (52) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
5. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
6. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
7. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
8. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
9. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
13. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
14. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::fermerLesAvis() → Navigation::geste()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::fermerLesAvis() → Navigation::geste() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
17. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
18. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
21. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
22. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
23. expect(placeDeLaCarte($onglet))->toBe(['sousLaBarre' => true, 'aDroite' => true, 'annoncee' => true, 'boutons' => ['Voir']]) ⟵ $parcoursDesCartes()
24. expect(pastilleDeLaCloche($onglet))->toBe((string) $compte->unreadNotifications()->count()) ⟵ $parcoursDesCartes()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
28. expect(DatabaseNotification::query()->findOrFail($nouvelle->getKey())->getAttributes())->toBe($nouvelle->getAttributes()) ->and(pastilleDeLaCloche($onglet))->toBe((string) $compte->unreadNotifications()->count()) ⟵ $parcoursDesCartes()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::fermerLaFenetre() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
35. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
36. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
37. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
38. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
39. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
40. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreLaPage() → Navigation::attendreQue()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::attendreLaPage() → Navigation::attendre()
42. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
43. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
44. expect($aOuvrir->fresh()?->read_at)->not->toBeNull() ->and($nouvelle->fresh()?->read_at)->toBeNull() ⟵ $parcoursDesCartes()
45. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
47. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
49. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
50. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
51. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
52. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « la propriétaire voit glisser dans l’espace de la société la carte de chaque notification arrivée, la ferme, et ouvre la fiche par son bouton »

- **Ligne** : 341
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->call($this, $equipe->proprietaire, 'societe', fn (string $titre, ?string $url): Notification => new AvisDeLEquipe($equipe->societe, $titre, 'Le tex…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (52) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
5. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
6. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
7. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
8. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
9. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
13. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
14. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::fermerLesAvis() → Navigation::geste()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::fermerLesAvis() → Navigation::geste() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
17. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
18. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
21. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
22. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
23. expect(placeDeLaCarte($onglet))->toBe(['sousLaBarre' => true, 'aDroite' => true, 'annoncee' => true, 'boutons' => ['Voir']]) ⟵ $parcoursDesCartes()
24. expect(pastilleDeLaCloche($onglet))->toBe((string) $compte->unreadNotifications()->count()) ⟵ $parcoursDesCartes()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
28. expect(DatabaseNotification::query()->findOrFail($nouvelle->getKey())->getAttributes())->toBe($nouvelle->getAttributes()) ->and(pastilleDeLaCloche($onglet))->toBe((string) $compte->unreadNotifications()->count()) ⟵ $parcoursDesCartes()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::fermerLaFenetre() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
35. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
36. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
37. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
38. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
39. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
40. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreLaPage() → Navigation::attendreQue()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::attendreLaPage() → Navigation::attendre()
42. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
43. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
44. expect($aOuvrir->fresh()?->read_at)->not->toBeNull() ->and($nouvelle->fresh()?->read_at)->toBeNull() ⟵ $parcoursDesCartes()
45. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
47. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
49. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
50. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
51. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
52. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le collaborateur voit glisser dans l’espace du cabinet la carte de chaque notification arrivée, la ferme, et ouvre la fiche par son bouton »

- **Ligne** : 348
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->call($this, $equipe->collaborateur, 'cabinet', fn (string $titre, ?string $url): Notification => new AvisDuCabinet($equipe->cabinet, $titre, 'Le te…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (52) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCaseDuNavigateur::societeComplete() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
5. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
6. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
7. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
8. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
9. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
10. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
11. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
12. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
13. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
14. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::fermerLesAvis() → Navigation::geste()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::fermerLesAvis() → Navigation::geste() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
17. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
18. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
21. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
22. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
23. expect(placeDeLaCarte($onglet))->toBe(['sousLaBarre' => true, 'aDroite' => true, 'annoncee' => true, 'boutons' => ['Voir']]) ⟵ $parcoursDesCartes()
24. expect(pastilleDeLaCloche($onglet))->toBe((string) $compte->unreadNotifications()->count()) ⟵ $parcoursDesCartes()
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
28. expect(DatabaseNotification::query()->findOrFail($nouvelle->getKey())->getAttributes())->toBe($nouvelle->getAttributes()) ->and(pastilleDeLaCloche($onglet))->toBe((string) $compte->unreadNotifications()->count()) ⟵ $parcoursDesCartes()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
32. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::fermerLaFenetre() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
35. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreQue()
36. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
37. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
38. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste()
39. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
40. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ $parcoursDesCartes() → Navigation::attendreLaPage() → Navigation::attendreQue()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::attendreLaPage() → Navigation::attendre()
42. $this->onglet->assertSee($texte) ⟵ $parcoursDesCartes() → Navigation::voir()
43. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ $parcoursDesCartes() → Navigation::voir()
44. expect($aOuvrir->fresh()?->read_at)->not->toBeNull() ->and($nouvelle->fresh()?->read_at)->toBeNull() ⟵ $parcoursDesCartes()
45. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
47. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ $parcoursDesCartes() → Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
49. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
50. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
51. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
52. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « une carte arrivée sous la souris immobile s’en va seule au bout de son temps »

- **Ligne** : 364
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : aides : `societeComplete()` ; horloge : `$this->travel(1)` ; `$this->travel(2)` ; comptes : `$this->seConnecter($compte, panneau: 'societe')`.
- **Geste** : `(new AvisDeLEquipe($equipe->societe, $titre, 'Le texte de la notification.', null))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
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
14. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLesAvis() → Navigation::geste()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLesAvis() → Navigation::geste() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
17. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
18. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
19. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
20. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
21. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
22. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
23. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
24. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
25. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
26. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
28. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
29. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
30. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
31. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
32. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
33. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
34. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
35. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le focus d’un appui de la souris ne retient pas la carte, celui du clavier la retient »

- **Ligne** : 402
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : aides : `societeComplete()` ; horloge : `$this->travel(1)` ; `$this->travel(2)` ; comptes : `$this->seConnecter($compte, panneau: 'cabinet')`.
- **Geste** : `(new AvisDuCabinet($equipe->cabinet, $titre, 'Le texte de la notification.', null))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (36) :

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
14. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLesAvis() → Navigation::geste()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLesAvis() → Navigation::geste() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
17. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
18. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
19. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
20. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
21. expect($onglet->page()->evaluate('() => document.activeElement.matches(".piliqi-carte__fermer") && ! document.activeElement.matches(":focus-visible")'))->toBeTrue('La croix n\'a pas pris le focus de l\'appui de la souris.')
22. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
23. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
24. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
25. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
26. expect($onglet->page()->evaluate('() => document.activeElement.matches(".piliqi-carte__fermer:focus-visible")'))->toBeTrue()
27. expect($restee)->toBeTrue($restee === true ? '' : 'La carte tenue au clavier est partie avant que le clavier la quitte.'.PHP_EOL.releveDesCartes($onglet, $compte)())
28. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
33. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
34. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
35. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
36. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « la croix d’une carte, la cloche et les croix de sa liste restent actives pendant que la page regarde les notifications »

- **Ligne** : 449
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : aides : `societeComplete()` ; horloge : `$this->travel(1)` ; `$this->travel(2)` ; comptes : `$this->seConnecter($compte, panneau: 'app')`.
- **Geste** : `(new AvisDeLEquipe($equipe->societe, 'Notification arrivée pendant la visite', 'Le texte de la notification.', null))` ; `->click()`.
- **Ce qui change** :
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
14. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLesAvis() → Navigation::geste()
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLesAvis() → Navigation::geste() → Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
17. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
18. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
21. expect($etat)->toBe(['croix' => false, 'cloche' => false, 'focusDuClavier' => true, 'croixDeLaListe' => false, 'croixDeLaNotification' => false], 'Pendant le regard : '.ValeurSimple::enTexte(json_encode($etat)).PHP_EOL.releveDesCartes($onglet, $compte)())
22. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
23. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
24. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
25. expect($onglet->page()->evaluate('() => window.__regardsRetenus.size > 0'))->toBeTrue('Les clics ne sont pas tombés pendant le regard.')
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendre()
27. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::cliquer() → Navigation::geste()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
29. $this->onglet->assertSee($texte) ⟵ Navigation::voir()
30. Assert::fail($absent->getMessage().PHP_EOL.$releve()) ⟵ Navigation::voir()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::fermerLaFenetre() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::fermerLaFenetre() → Navigation::geste() → Navigation::attendre()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
35. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste()
36. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::seDeconnecter() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
37. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
38. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
39. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
40. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
