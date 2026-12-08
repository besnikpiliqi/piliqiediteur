# `tests/Browser/Parcours/EcartDesPrixDAchatTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (10)
- **Objet** : Tableau de bord, « À faire », graphiques et téléchargements en navigateur.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 614 ; sorts : adapter 10

## « le propriétaire ajoute la carte dans l’espace de la société, la lit comme la maquette, choisit un mois au clic, à Entrée et à Espace, ouvre les liens « Voir… », et retrouve l’affichage, pas le mois, après le rechargement »

- **Ligne** : 32
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `societeComplete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire, panneau: 'societe')`.
- **Geste** : `->press('Enter')` ; `->press('Space')` ; `->click()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (117) :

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
25. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
26. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
27. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
28. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
29. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
30. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
31. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
32. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
33. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
35. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
36. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
37. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
38. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
39. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
41. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
42. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
43. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::attendreQue()
44. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
45. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
47. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
49. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
50. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
51. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
52. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
53. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
54. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
55. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
56. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
57. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
58. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
59. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
60. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
61. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
62. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
63. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
64. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
65. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
66. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
67. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
68. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
69. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
70. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
71. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
72. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
73. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
74. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
75. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
76. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
77. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
78. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
79. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
80. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
81. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
82. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
83. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
84. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
85. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
86. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
87. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
88. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
89. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
90. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
91. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
92. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
93. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
94. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
95. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
96. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
97. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
98. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
99. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
100. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
101. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
102. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
103. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
104. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::aller() → Navigation::attendre()
105. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendre()
106. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
107. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
108. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
109. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
110. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
111. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
112. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
113. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
114. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
115. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
116. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
117. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « cliquer sur chacun des douze mois, puis Entrée et Espace, change le mois affiché sans aucune requête : ni la page, ni le serveur, ni la base ne sont appelés, le mois garde le focus et reste annoncé, et la période ou le magasin le remettent au départ »

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `societeComplete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire, panneau: 'societe')`.
- **Geste** : `->click()` ; `->press($touche)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (123) :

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
25. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
28. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
29. expect($appel['lancees'])->toBe(1) ->and($appel['reponses'])->toHaveCount(1) ->and($appel['sql'])->not->toBe([])
30. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
31. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
32. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
33. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
34. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
35. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
36. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
37. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
38. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
39. expect($affiches)->toBe($attendu, "{$contexte} : le texte affiché pour le mois {$mois} n'est pas sa lecture") ⟵ CarteDeLEcartDesPrixDAchat::verifierLesTextes()
40. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
41. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
42. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
43. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
44. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
45. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
46. expect($affiches)->toBe($attendu, "{$contexte} : le texte affiché pour le mois {$mois} n'est pas sa lecture") ⟵ CarteDeLEcartDesPrixDAchat::verifierLesTextes()
47. expect($ecart)->toBeNull("{$contexte} (mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifierLeMois()
48. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
49. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
50. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
51. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
52. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
53. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
54. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
55. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
56. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
57. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
58. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
59. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
60. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
61. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
62. expect($affiches)->toBe($attendu, "{$contexte} : le texte affiché pour le mois {$mois} n'est pas sa lecture") ⟵ CarteDeLEcartDesPrixDAchat::verifierLesTextes()
63. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
64. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
65. expect($onglet->page()->evaluate('() => window.scrollY'))->toBe($defilement, "{$touche} sur la colonne du mois {$mois} fait défiler la page")
66. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
67. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
68. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
69. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
70. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
71. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
72. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
73. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
74. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
75. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
76. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
77. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
78. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
79. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
80. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
81. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
82. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
83. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
84. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
85. expect($affiches)->toBe($attendu, "{$contexte} : le texte affiché pour le mois {$mois} n'est pas sa lecture") ⟵ CarteDeLEcartDesPrixDAchat::verifierLesTextes()
86. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
87. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
88. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
89. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
90. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
91. expect($affiches)->toBe($attendu, "{$contexte} : le texte affiché pour le mois {$mois} n'est pas sa lecture") ⟵ CarteDeLEcartDesPrixDAchat::verifierLesTextes()
92. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
93. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
94. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
95. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
96. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
97. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
98. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
99. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
100. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
101. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
102. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
103. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
104. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
105. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
106. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
107. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
108. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteSansServeur() → Navigation::geste()
109. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
110. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ Navigation::gesteSansServeur()
111. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ Navigation::gesteSansServeur()
112. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ Navigation::gesteSansServeur()
113. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
114. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
115. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
116. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
117. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
118. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
119. expect($affiches)->toBe($attendu, "{$contexte} : le texte affiché pour le mois {$mois} n'est pas sa lecture") ⟵ CarteDeLEcartDesPrixDAchat::verifierLesTextes()
120. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
121. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
122. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
123. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le propriétaire ajoute la carte dans le panneau d’un magasin, la lit comme la maquette, sans nom de magasin ni filtre »

- **Ligne** : 168
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `societeComplete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (54) :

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
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
21. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
22. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
23. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
26. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
27. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
28. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
29. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
30. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
33. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
34. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
35. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
36. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
37. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
39. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
41. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::attendreQue()
42. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
43. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
45. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
47. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
48. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
49. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
50. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
51. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
52. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
53. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
54. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « un administrateur à qui le propriétaire coche les graphiques voit la carte de son magasin comme la maquette »

- **Ligne** : 179
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `societeComplete()`, `responsableDeTest()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : `$this->seConnecter($nina, panneau: 'societe')`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (50) :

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
21. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
24. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
25. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
26. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
28. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
31. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
32. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
33. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
34. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
35. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
36. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
37. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
39. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::attendreQue()
40. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
41. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
42. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
43. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
45. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
46. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
47. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
48. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
49. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
50. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « un responsable à qui le propriétaire coche les graphiques voit la carte dans le panneau de son magasin comme la maquette »

- **Ligne** : 192
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `societeComplete()`, `responsableDeTest()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : `$this->seConnecter($lea)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (52) :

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
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
21. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
22. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
23. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
26. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
27. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
28. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
29. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
30. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
33. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
34. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
35. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
36. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
37. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
39. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
40. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
41. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::attendreQue()
42. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
43. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
45. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
46. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
47. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
48. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
49. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
50. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
51. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
52. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « le propriétaire du cabinet et le collaborateur à qui le client est confié voient la carte sur la page des graphiques du client comme la maquette »

- **Ligne** : 205
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : préparation : with ; aides : `societeComplete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : `$this->seConnecter($societe->{$compte}, panneau: 'cabinet')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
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
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
17. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
21. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
22. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
23. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
24. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
25. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
26. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
27. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
28. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
29. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
30. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
31. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
32. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
33. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
34. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
35. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
36. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
37. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
38. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
39. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
40. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
41. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
42. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
43. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
45. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::attendreQue()
46. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
47. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
48. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
49. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
50. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
51. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
52. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
53. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
54. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
55. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
56. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « l’expert-comptable déclaré voit la carte sur « Tableau de bord de la société » comme la maquette »

- **Ligne** : 219
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-03-09 08:00:00'))` ; comptes : `$this->seConnecter($marc)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (50) :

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
13. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendre()
14. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
15. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
16. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
17. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
19. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
20. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::ajouter() → Navigation::attendreQue()
21. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
24. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
25. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
26. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
28. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur() → Navigation::geste() → Navigation::attendre()
31. Assert::assertSame(0, $activite['lancees'], ucfirst($description).' a lancé '.$activite['lancees'].' requête(s) depuis la page (fetch ou XMLHttpRequest).') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
32. Assert::assertSame([], $activite['reponses'], ucfirst($description).' a appelé le serveur : '.implode(' ; ', $activite['reponses'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
33. Assert::assertSame([], $activite['sql'], ucfirst($description).' a interrogé la base : '.implode(' ; ', $activite['sql'])) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteSansServeur()
34. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
35. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
36. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
37. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
38. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
39. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::attendreQue()
40. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
41. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
42. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
43. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
44. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ CarteDeLEcartDesPrixDAchat::verifier() → Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
45. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::attendreLeMoisChoisi() → Navigation::attendreQue()
46. expect($ecart)->toBeNull("{$contexte} ({$affichage}, mois {$mois}) : premier écart avec la maquette : {$ecart}") ⟵ CarteDeLEcartDesPrixDAchat::verifier() → CarteDeLEcartDesPrixDAchat::verifierLaMaquette()
47. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
48. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
49. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
50. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « un vendeur, une observatrice, un responsable sans la case et une société de services n’ont ni la carte ni son menu »

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `societeComplete()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::instantDuTest())` ; comptes : `$this->seConnecter($compte)` ; `$this->seConnecter($proprietaire, panneau: 'societe')`.
- **Geste** : `app(TenantContext::class)`.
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
15. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::attendre()
16. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
17. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
18. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → PiloteLeNavigateur::naviguer() → Navigation::ouvrir() → Navigation::aller() → Navigation::attendre()
19. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::aller() → Navigation::attendre()
20. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
21. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
22. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste()
23. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::remplir() → Navigation::geste() → Navigation::attendre()
24. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste()
25. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::cliquerSur() → Navigation::cliquer() → Navigation::geste() → Navigation::attendre()
26. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendreQue()
27. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ TestCaseDuNavigateur::seConnecter() → Navigation::attendre()
28. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
29. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
30. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
31. $this->onglet->assertDontSee($texte) ⟵ Navigation::nePasVoir()
32. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
33. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
34. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
35. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « la carte d’une société sans aucun achat dit « Aucun achat ce mois-ci », et les liens « Voir… » et le menu y fonctionnent sans erreur »

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `societeComplete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire, panneau: 'societe')`.
- **Geste** : `->click()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (39) :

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
25. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
26. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
27. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
28. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::geste()
29. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::geste() → Navigation::attendre()
30. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
31. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
33. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
34. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
35. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
36. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
37. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
38. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
39. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## « la carte, ses tableaux ouverts, ne déborde pas à 1 280, 1 024 et 390 px de large : un tableau large défile dans son cadre, jamais la page »

- **Ligne** : 319
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `societeComplete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($societe->proprietaire, panneau: 'societe')`.
- **Geste** : `->click()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (38) :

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
29. Assert::fail(ucfirst($description).' a échoué sur '.$this->page()->url().' : '.$exception->getMessage()."\nCapture : tests/Browser/Screenshots/{$capture}.png") ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste()
30. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::geste() → Navigation::attendre()
31. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendreQue()
32. Assert::fail('Au bout de '.self::delai().' s, la page ne revient pas au repos (page '.$this->page()->url().').') ⟵ Navigation::gesteQuiAppelleLeServeur() → Navigation::attendre()
33. Assert::fail('Au bout de '.self::delai().' s, '.$motif.' (page '.$this->page()->url().').'.($releve === null ? '' : PHP_EOL.$releve())) ⟵ Navigation::attendreQue()
34. expect(defautsDeDebordementDeLaCarte($onglet))->toBe([], "affichage {$affichage}, à {$largeur} px")
35. Assert::fail('Le serveur a répondu par un refus ou une erreur que le test n\'attendait pas :'.PHP_EOL.implode(PHP_EOL, $inattendues)) ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal() → JournalDesReponses::verifier()
36. $this->assertSame([], $this->journal->attendusNonArrives(), 'Un refus attendu par le test n\'est pas arrivé.') ⟵ tearDown() → PiloteLeNavigateur::verifierLeJournal()
37. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
38. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
