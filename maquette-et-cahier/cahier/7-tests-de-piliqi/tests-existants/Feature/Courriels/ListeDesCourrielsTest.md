# `tests/Feature/Courriels/ListeDesCourrielsTest.php`

- **Sort du fichier** : garder
- **Module** : 1 (1)
- **Objet** : Envoi des e-mails.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 3 ; sorts : garder 1

## `test_chaque_e_mail_du_code_figure_dans_le_groupe_courriels_reels`

- **Ligne** : 28
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReflectionClass($classe))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($courriels, $liste)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
