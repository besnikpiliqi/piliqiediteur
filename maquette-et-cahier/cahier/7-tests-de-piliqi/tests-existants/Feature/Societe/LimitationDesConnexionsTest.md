# `tests/Feature/Societe/LimitationDesConnexionsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (16)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 136 ; sorts : adapter 14, garder 2

## `test_trop_d_echecs_pour_un_identifiant_et_une_adresse_ip_font_attendre_de_plus_en_plus`

- **Ligne** : 47
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(intdiv($attente, 2) + 1)` ; comptes : `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter($identifiant, 'pas-le-bon')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($saisie, 'pas-le-bon')), "échec {$rang}") ⟵ LimitationDesConnexionsTest::echouer()
3. $this->assertSame(LimitationDesConnexions::message(60), $this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)))
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($identifiant, 'pas-le-bon')))
5. $this->assertSame($message, $this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)))
6. $this->assertGuest()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_attente_croissante_se_garde_tant_que_les_echecs_se_suivent_jusqu_a_quinze_minutes`

- **Ligne** : 71
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel($precedente + 1)` ; `$this->travel(900 + LimitationDesConnexions::FENETRE_PAR_SAISIE_ET_ADRESSE + 1)` ; comptes : `$this->seConnecter($identifiant, 'pas-le-bon')` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($saisie, 'pas-le-bon')), "échec {$rang}") ⟵ LimitationDesConnexionsTest::echouer()
3. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($identifiant, 'pas-le-bon')))
4. $this->assertSame(LimitationDesConnexions::message($attente), $this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)), "après {$precedente} s")
5. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($identifiant, 'pas-le-bon')))
6. ->assertHasNoErrors()
7. $this->assertAuthenticatedAs($vendeur)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_trop_d_echecs_pour_un_identifiant_le_font_attendre_depuis_toute_adresse_ip`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->essayerDepuis("198.51.100.{$rang}", $identifiant, 'pas-le-bon')` ; `$this->essayerDepuis('192.0.2.200', $identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreurHttp($this->essayerDepuis("198.51.100.{$rang}", $identifiant, 'pas-le-bon')), "essai {$rang}")
3. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ LimitationDesConnexionsTest::essayerDepuis() → TestCase::instantaneLivewire()
4. ->assertOk() ⟵ LimitationDesConnexionsTest::essayerDepuis()
5. $this->assertSame(LimitationDesConnexions::message(LimitationDesConnexions::ATTENTE), $this->erreurHttp($this->essayerDepuis('192.0.2.200', $identifiant, self::MOT_DE_PASSE_CHOISI)))
6. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ LimitationDesConnexionsTest::essayerDepuis() → TestCase::instantaneLivewire()
7. ->assertOk() ⟵ LimitationDesConnexionsTest::essayerDepuis()
8. $this->assertNull($vendeur->refresh()->derniere_connexion_le)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_trop_d_echecs_depuis_une_adresse_ip_la_font_attendre_quel_que_soit_l_identifiant`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($this->identifiantInconnu(), 'pas-le-bon')` ; `$this->seConnecter((string) $vendeur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `$this->essayerDepuis('192.0.2.7', (string) $vendeur->identifiantDeConnexion(), 'pas-le-bon')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($this->identifiantInconnu(), 'pas-le-bon')), "essai {$rang}")
3. $this->assertSame(LimitationDesConnexions::message(LimitationDesConnexions::ATTENTE), $this->erreur($this->seConnecter((string) $vendeur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)))
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreurHttp($this->essayerDepuis('192.0.2.7', (string) $vendeur->identifiantDeConnexion(), 'pas-le-bon')))
5. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ LimitationDesConnexionsTest::essayerDepuis() → TestCase::instantaneLivewire()
6. ->assertOk() ⟵ LimitationDesConnexionsTest::essayerDepuis()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_compteurs_s_appliquent_aussi_a_un_identifiant_inexistant`

- **Ligne** : 126
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($inconnu, 'pas-le-bon')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($saisie, 'pas-le-bon')), "échec {$rang}") ⟵ LimitationDesConnexionsTest::echouer()
3. $this->assertSame(LimitationDesConnexions::message(60), $this->erreur($this->seConnecter($inconnu, 'pas-le-bon')))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_varier_l_ecriture_d_un_identifiant_ou_la_casse_d_une_adresse_ne_contourne_pas_les_compteurs`

- **Ligne** : 141
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($ecriture, 'pas-le-bon')` ; `$this->seConnecter(implode(' ', str_split($identifiant, 2)), self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter(strtoupper($adresse), 'password')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($ecriture, 'pas-le-bon')))
3. $this->assertSame(LimitationDesConnexions::message(60), $this->erreur($this->seConnecter(implode(' ', str_split($identifiant, 2)), self::MOT_DE_PASSE_CHOISI)))
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($ecriture, 'pas-le-bon')))
5. $this->assertSame(LimitationDesConnexions::message(60), $this->erreur($this->seConnecter(strtoupper($adresse), 'password')))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_connexions_reussies_d_un_meme_poste_ne_bloquent_pas_les_vendeurs_suivants`

- **Ligne** : 163
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter((string) $vendeur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertAuthenticatedAs($vendeur)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_compte_n_est_jamais_bloque_definitivement`

- **Ligne** : 180
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(1)` ; `$this->travel(LimitationDesConnexions::ATTENTE + 1)` ; comptes : `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `app(LimitationDesConnexions::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(LimitationDesConnexions::message(LimitationDesConnexions::ATTENTE), $this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)))
3. ->assertHasNoErrors()
4. $this->assertAuthenticatedAs($vendeur)
5. $this->assertSame(StatutCompte::Actif, $vendeur->refresh()->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_echecs_depuis_ailleurs_ne_bloquent_pas_le_titulaire_sur_son_poste`

- **Ligne** : 202
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Entrée à créer** : `tests/Feature/Societe/LimitationDesConnexionsTest` · `test_des_echecs_depuis_ailleurs_ne_bloquent_pas_le_titulaire_sur_son_poste` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI, $poste)`.
- **Geste** : `$this->essayerDepuis("198.51.100.{$rang}", $identifiant, 'pas-le-bon')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors() ⟵ LimitationDesConnexionsTest::posteConnuDe()
3. $this->assertNotSame('', $temoin) ⟵ LimitationDesConnexionsTest::posteConnuDe()
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($saisie, 'pas-le-bon')), "échec {$rang}") ⟵ LimitationDesConnexionsTest::echouer()
5. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ LimitationDesConnexionsTest::essayerDepuis() → TestCase::instantaneLivewire()
6. ->assertOk() ⟵ LimitationDesConnexionsTest::essayerDepuis()
7. $this->assertSame(LimitationDesConnexions::message(LimitationDesConnexions::ATTENTE), $this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)))
8. ->assertHasNoErrors()
9. $this->assertAuthenticatedAs($vendeur)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_trente_echecs_depuis_l_adresse_du_magasin_ne_bloquent_pas_les_postes_connus`

- **Ligne** : 222
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($this->identifiantInconnu(), 'pas-le-bon')` ; `$this->seConnecter((string) $inconnuDuPoste->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter((string) $connu->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI, $poste)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors() ⟵ LimitationDesConnexionsTest::posteConnuDe()
3. $this->assertNotSame('', $temoin) ⟵ LimitationDesConnexionsTest::posteConnuDe()
4. $this->assertSame(LimitationDesConnexions::message(LimitationDesConnexions::ATTENTE), $this->erreur($this->seConnecter((string) $inconnuDuPoste->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)))
5. ->assertHasNoErrors()
6. $this->assertAuthenticatedAs($connu)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dix_echecs_de_suite_avec_un_temoin_de_poste_le_font_ignorer_une_heure`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Entrée à créer** : `tests/Feature/Societe/LimitationDesConnexionsTest` · `test_dix_echecs_de_suite_avec_un_temoin_de_poste_le_font_ignorer_une_heure` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travel(LimitationDesConnexions::UNE_HEURE + 1)` ; comptes : `$this->seConnecter($identifiant, 'pas-le-bon', $poste)` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI, $poste)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors() ⟵ LimitationDesConnexionsTest::posteConnuDe()
3. $this->assertNotSame('', $temoin) ⟵ LimitationDesConnexionsTest::posteConnuDe()
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($identifiant, 'pas-le-bon', $poste)), "essai {$rang}")
5. $this->assertSame(LimitationDesConnexions::message(60), $this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI, $poste)))
6. ->assertHasNoErrors()
7. $this->assertAuthenticatedAs($vendeur)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_poste_connu_reste_ignore_l_heure_qui_suit_son_dixieme_echec_meme_etale`

- **Ligne** : 268
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Entrée à créer** : `tests/Feature/Societe/LimitationDesConnexionsTest` · `test_un_poste_connu_reste_ignore_l_heure_qui_suit_son_dixieme_echec_meme_etale` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 09:55:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:50:00'))` ; `$this->travelTo(self::aParis('2026-10-09 11:05:00'))` ; comptes : `$this->seConnecter($identifiant, 'pas-le-bon', $poste)` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI, $poste)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors() ⟵ LimitationDesConnexionsTest::posteConnuDe()
3. $this->assertNotSame('', $temoin) ⟵ LimitationDesConnexionsTest::posteConnuDe()
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($identifiant, 'pas-le-bon', $poste)), "essai {$rang}")
5. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($identifiant, 'pas-le-bon', $poste)))
6. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($identifiant, 'pas-le-bon', $poste)), "essai ignoré {$rang}")
7. $this->assertSame(LimitationDesConnexions::message(60), $this->erreur($this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI, $poste)))
8. ->assertHasNoErrors()
9. $this->assertAuthenticatedAs($vendeur)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_est_prevenu_quand_un_identifiant_de_sa_societe_depasse_le_seuil_d_echecs`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Entrée à créer** : `tests/Feature/Societe/LimitationDesConnexionsTest` · `test_le_proprietaire_est_prevenu_quand_un_identifiant_de_sa_societe_depasse_le_seuil_d_echecs` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->essayerDepuis("198.51.100.{$rang}", $identifiant, 'pas-le-bon')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ LimitationDesConnexionsTest::essayerDepuis() → TestCase::instantaneLivewire()
3. ->assertOk() ⟵ LimitationDesConnexionsTest::essayerDepuis()
4. $this->assertCount(1, $avis)
5. $this->assertStringContainsString('Le compte de Paul a reçu plus de 20 essais', $avis->first()->texte)
6. $this->assertStringNotContainsString($identifiant, $avis->first()->texte)
7. Notification::assertNotSentTo($vendeur, AvisDeLEquipe::class)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_alerte_du_seuil_part_en_file`

- **Ligne** : 321
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Entrée à créer** : `tests/Feature/Societe/LimitationDesConnexionsTest` · `test_l_alerte_du_seuil_part_en_file` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->essayerDepuis("198.51.100.{$rang}", (string) $vendeur->identifiantDeConnexion(), 'pas-le-bon')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ LimitationDesConnexionsTest::essayerDepuis() → TestCase::instantaneLivewire()
3. ->assertOk() ⟵ LimitationDesConnexionsTest::essayerDepuis()
4. Queue::assertPushed(AlerterDuSeuilDEchecsJob::class, fn (AlerterDuSeuilDEchecsJob $tache): bool => $tache->compteId === (int) $vendeur->id)
5. Queue::assertPushed(AlerterDuSeuilDEchecsJob::class, 1)
6. Notification::assertNothingSent()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cle_d_une_saisie_n_est_pas_son_empreinte_sans_cle`

- **Ligne** : 341
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Entrée à créer** : `tests/Feature/Societe/LimitationDesConnexionsTest` · `test_la_cle_d_une_saisie_n_est_pas_son_empreinte_sans_cle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `membre()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReflectionProperty(ArrayStore::class, 'storage'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringNotContainsString($identifiant, $cle)
3. $this->assertStringNotContainsString(hash('sha256', $identifiant), $cle)
4. $this->assertSame('connexion-paire:'.hash_hmac('sha256', $identifiant, hash_hkdf('sha256', (string) base64_decode(substr((string) config('app.key'), 7), true), 32, 'limitation-des-connexions')).':'.hash_hmac('sha256', '127.0.0.1', hash_hkdf('sha256', (string) base64_decode(substr((string) config('app.key'), 7), true), 32, 'limitation-des-connexions')), $cle)
5. $this->assertNotSame($cle, $limitation->cle('paire', $identifiant, '127.0.0.1'))
6. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreur($this->seConnecter($saisie, 'pas-le-bon')), "échec {$rang}") ⟵ LimitationDesConnexionsTest::echouer()
7. $this->assertInstanceOf(ArrayStore::class, $magasin)
8. $this->assertStringContainsString('connexion-', $cles)
9. $this->assertStringNotContainsString($identifiant, $cles)
10. $this->assertStringNotContainsString(hash('sha256', $identifiant), $cles)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_essais_ou_le_mot_de_passe_egale_l_identifiant_alertent_l_editeur_sans_identifiant_dans_le_journal`

- **Ligne** : 369
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($dernier, $dernier)` ; `$this->seConnecter($this->identifiantInconnu(), 'pas-la-saisie')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $journaux)
3. $this->assertSame(Connexion::MESSAGE_ECHEC.' '.Connexion::MESSAGE_POSTE, $this->erreur($this->seConnecter($dernier, $dernier)))
4. $this->assertCount(1, $journaux)
5. $this->assertSame(['warning', LimitationDesConnexions::MESSAGE_ALERTE_EDITEUR], array_slice($journaux[0], 0, 2))
6. $this->assertStringNotContainsString($dernier, implode(' ', $journaux[0]))
7. $this->assertDoesNotMatchRegularExpression('/\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}/', implode(' ', $journaux[0]))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
