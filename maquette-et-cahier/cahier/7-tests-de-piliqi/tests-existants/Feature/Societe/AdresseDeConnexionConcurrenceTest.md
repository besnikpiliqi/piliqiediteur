# `tests/Feature/Societe/AdresseDeConnexionConcurrenceTest.php`

- **Sort du fichier** : garder
- **Module** : 2 (2)
- **Objet** : Inscription, vérification de la société et connexion du propriétaire.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 24 ; sorts : garder 2

## `test_deux_confirmations_simultanees_de_la_meme_adresse_n_en_posent_qu_une`

- **Ligne** : 50
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE`.
- **Geste** : `$this->saisirLeCodeCommeUneAutrePersonne($this->inscrireUneSociete(null, 'premiere@exemple.fr'), self::ADRESSE)` ; `$this->saisirLeCodeCommeUneAutrePersonne($this->inscrireUneSociete(null, 'seconde@exemple.fr'), self::ADRESSE)` ; `app(ConfirmerNouvelleAdresseAction::class)` ; `->handle($jetonDuSecond, User::query()->findOrFail($secondId))` ; `->handle($jetonDuPremier, $premier)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (14) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
2. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
4. $this->assertInstanceOf(ConfirmationNouvelleAdresseMail::class, $mail, "Aucun lien de confirmation n'est parti à {$adresse}.") ⟵ TestCase::jetonDeLAdresseEnAttente()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
7. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
8. $this->assertFalse($resultat->successful())
9. $this->assertStringContainsString(ConfirmerNouvelleAdresseAction::MESSAGE_ADRESSE_INUTILISABLE, $resultat->errorOutput())
10. $this->assertSame([self::ADRESSE, null], [$premier->refresh()->email, $second->refresh()->email])
11. $this->assertSame([null, null], [$second->nouvelle_adresse, ConfirmerNouvelleAdresseAction::compteEnAttente($jetonDuSecond)])
12. $this->assertSame([(int) $premier->getKey()], User::query()->where('role_societe', RoleSociete::Proprietaire->value)->where('email', self::ADRESSE)->pluck('id')->map(intval(...))->all())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_d_adresse_pendant_la_cloture_ne_rend_aucune_adresse_au_compte`

- **Ligne** : 81
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DemanderUneNouvelleAdresseAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), 'jeanne.b@exemple.fr')` ; `app(CloreLInscriptionAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
2. $this->assertTrue(app(CloreLInscriptionAction::class)->cloreSansCode($societe->fresh(), self::aParis('2026-10-05 10:00:00')))
3. $this->assertInstanceOf(InvokedProcess::class, $concurrente)
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString(DemanderUneNouvelleAdresseAction::MESSAGE_INSCRIPTION_CLOSE, $resultat->errorOutput())
7. $this->assertSame([null, null, null, null], [$proprietaire->email, $proprietaire->nouvelle_adresse, $proprietaire->nouvelle_adresse_jeton_hache, $proprietaire->nouvelle_adresse_expire_le])
8. $this->assertNull(FournisseurDesComptes::proprietaireDeLAdresse('jeanne.b@exemple.fr'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
