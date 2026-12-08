# `tests/Feature/Societe/ConnexionParIdentifiantTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (27)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 27 ; **assertions** (développées dans les aides) : 242 ; sorts : adapter 19, garder 8

## `test_un_membre_se_connecte_avec_son_identifiant_avec_ou_sans_espaces_ni_tirets`

- **Ligne** : 61
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_administrateur_voit_l_identifiant_par_un_geste_inscrit`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($ecriture, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertAuthenticatedAs($vendeur, null)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_se_connecte_avec_son_adresse_ou_son_identifiant`

- **Ligne** : 73
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_premier_mot_de_passe_est_l_identifiant_jamais_envoye`
- **Données de départ** : aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($saisie, 'password')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertAuthenticatedAs($proprietaire)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_de_contact_d_un_autre_compte_n_ouvre_jamais_ce_compte`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter('paul@example.test', self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([Connexion::MESSAGE_ECHEC], $this->seConnecter('paul@example.test', self::MOT_DE_PASSE_CHOISI)->errors()->get('data.login'))
3. $this->assertGuest()
4. $this->assertNull($vendeur->refresh()->premiere_connexion_le)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_identifiant_inconnu_un_mot_de_passe_faux_un_compte_suspendu_ou_retire_recoivent_la_meme_reponse`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($saisie, $motDePasse)`.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([Connexion::MESSAGE_ECHEC], $page->errors()->get('data.login'), $saisie)
3. $this->assertSame([null, null], [$page->get('data.login'), $page->get('data.password')])
4. $this->assertGuest()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_identifiant_inconnu_fait_la_meme_verification_de_hachage`

- **Ligne** : 129
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_identifiant_pour_mot_de_passe_seulement_sur_un_poste_reconnu`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `compterLesVerifications()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($saisie, 'pas-le-bon')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasErrors(['data.login'])
3. $this->assertSame([1, 0], [$hachage->verifications, $hachage->creations], $cas)
4. $this->assertSame(['bcrypt', (int) config('hashing.bcrypt.rounds')], [password_get_info($hachage->empreintes[0])['algoName'], password_get_info($hachage->empreintes[0])['options']['cost'] ?? null], $cas)
5. $this->assertSame($requetesParCas['inconnu'], $requetesParCas['mauvais mot de passe'])
6. $this->assertSame($requetesParCas['adresse inconnue'], $requetesParCas['adresse de contact'])
7. $this->assertStringContainsString("'timebox_duration' => (int) env('AUTH_DELAI_CONSTANT_US', 500000)", (string) $config)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_en_attente_ou_d_une_inscription_close_coute_comme_une_adresse_inconnue`

- **Ligne** : 166
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Entrée à créer** : `tests/Feature/Societe/ConnexionParIdentifiantTest` · `test_une_adresse_en_attente_ou_d_une_inscription_close_coute_comme_une_adresse_inconnue` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `inscrireUneSociete()`, `compterLesVerifications()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->seConnecter($saisie, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `$this->saisirLeCodeCommeUneAutrePersonne($this->inscrireUneSociete(null, 'inscrit@example.test'), 'representante@example.test')` ; `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
2. $this->assertSame([Connexion::MESSAGE_ECHEC], $page->errors()->get('data.login'), $cas)
3. $this->assertGuest()
4. $this->assertSame([1, 0], [$hachage->verifications, $hachage->creations], $cas)
5. $this->assertSame(['bcrypt', (int) config('hashing.bcrypt.rounds')], [password_get_info($hachage->empreintes[0])['algoName'], password_get_info($hachage->empreintes[0])['options']['cost'] ?? null], $cas)
6. $this->assertSame([$requetesParCas['adresse inconnue'], $requetesParCas['adresse inconnue']], [$requetesParCas['adresse en attente'], $requetesParCas['adresse d\'une inscription close']])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_garde_sans_le_fournisseur_des_comptes_est_refusee_avant_toute_recherche`

- **Ligne** : 203
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_recherche_nom_ou_identifiant_ne_trouve_que_ce_que_le_lecteur_lit`
- **Données de départ** : aides : `proprietaireDe()`, `ouvrirUneSociete()`, `compterLesVerifications()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($proprietaire->email, 'password')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->seConnecter($proprietaire->email, 'password'), LogicException::class, 'La connexion du panneau passe par une garde de session sur le fournisseur des comptes (voir config/auth.php).')
3. $this->assertSame(0, $hachage->verifications)
4. $this->assertGuest()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_saisie_qui_n_a_pas_huit_chiffres_est_signalee_sans_rien_reveler`

- **Ligne** : 215
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`
- **Données de départ** : aides : `ouvrirUneSociete()`, `compterLesVerifications()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($saisie, 'peu-importe')`.
- **Geste** : `app(LimitationDesConnexions::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([IdentifiantDeConnexion::MESSAGE_FORME], $this->seConnecter($saisie, 'peu-importe')->errors()->get('data.login'), $saisie)
3. $this->assertSame(0, $hachage->verifications)
4. $this->assertSame(0, app(LimitationDesConnexions::class)->attente('1234567', '127.0.0.1', false))
5. $this->assertGuest()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_dont_le_mot_de_passe_est_l_identifiant_se_connecte_et_recoit_l_alerte_a_sa_premiere_connexion`

- **Ligne** : 234
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_premier_mot_de_passe_est_l_identifiant_jamais_envoye`
- **Données de départ** : aides : `ouvrirUneSociete()`, `compteAuMotDePasseIdentifiant()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant, postes: $poste)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. ->assertNotified('Changez votre mot de passe')
4. $this->assertAuthenticatedAs($compte)
5. $this->assertNotNull($compte->refresh()->premiere_connexion_le)
6. ->assertHasNoErrors()
7. ->assertNotNotified('Changez votre mot de passe')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_est_prevenu_de_la_premiere_connexion_de_chaque_compte`

- **Ligne** : 254
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_premier_mot_de_passe_est_l_identifiant_jamais_envoye`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter((string) $vendeur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter((string) $administrateur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI, '…` ; `$this->seConnecter($proprietaire->email, 'password')`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. ->assertHasNoErrors()
4. ->assertHasNoErrors()
5. ->assertHasNoErrors()
6. $this->assertCount(2, $avis)
7. $this->assertSame('Paul s\'est connecté à son compte pour la première fois.', $avis->first()->texte)
8. $this->assertCount(2, $this->entreesDAudit($magasin->societe, ActionAuditee::PremiereConnexion))
9. $this->assertNotNull($proprietaire->refresh()->premiere_connexion_le)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_connexion_refusee_ne_compte_ni_comme_premiere_ni_comme_derniere_connexion`

- **Ligne** : 279
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_premier_mot_de_passe_est_l_identifiant_jamais_envoye`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter((string) $suspendu->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter((string) $retire->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)` ; `$this->seConnecter((string) $vendeur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI, 'societe…`.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasErrors(['data.login'])
3. ->assertHasErrors(['data.login'])
4. ->assertHasErrors(['data.login'])
5. $this->assertSame([null, null], [$compte->refresh()->premiere_connexion_le, $compte->derniere_connexion_le])
6. Notification::assertNothingSentTo($proprietaire)
7. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::PremiereConnexion))
8. $this->assertGuest()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_personne_voit_sa_connexion_precedente_a_chaque_connexion`

- **Ligne** : 302
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 09:15:00'))` ; `$this->travelTo(self::aParis('2026-10-13 14:40:00'))` ; `$this->travelTo(self::aParis('2026-10-14 08:05:00'))` ; comptes : `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. ->assertNotNotified('Votre connexion précédente : le 12/10/2026 à 09:15')
4. ->assertNotified('Votre connexion précédente : le 12/10/2026 à 09:15')
5. ->assertNotified('Votre connexion précédente : le 13/10/2026 à 14:40')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_compteurs_ignorent_un_x_forwarded_for_venu_d_un_proxy_non_declare`

- **Ligne** : 323
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`
- **Entrée à créer** : `tests/Feature/Societe/ConnexionParIdentifiantTest` · `test_les_compteurs_ignorent_un_x_forwarded_for_venu_d_un_proxy_non_declare` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/app/login')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. ->assertOk()
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreurDeConnexion($essayer($forge, $rang)))
5. $this->assertSame(LimitationDesConnexions::message(60), $this->erreurDeConnexion($essayer($forge, 99)))
6. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreurDeConnexion($essayer($suivi, $rang)), "essai {$rang}")
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_liste_de_mandataires_trop_large_ne_fait_croire_aucun_x_forwarded_for`

- **Ligne** : 370
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_administrateur_voit_l_identifiant_par_un_geste_inscrit`
- **Entrée à créer** : `tests/Feature/Societe/ConnexionParIdentifiantTest` · `test_une_liste_de_mandataires_trop_large_ne_fait_croire_aucun_x_forwarded_for` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/app/login')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. ->assertOk()
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreurDeConnexion($essayer($saisie, $rang)), "essai {$rang}")
5. $this->assertSame(LimitationDesConnexions::message(60), $this->erreurDeConnexion($essayer($saisie, 99)))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mandataire_ne_croit_que_les_adresses_et_plages_etroites_declarees`

- **Ligne** : 391
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Entrée à créer** : `tests/Feature/Societe/ConnexionParIdentifiantTest` · `test_le_mandataire_ne_croit_que_les_adresses_et_plages_etroites_declarees` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new FaireConfianceAuxMandataires)` ; `->handle($requete, fn (Request $lue) => response((string) $lue->ip()))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame('10.0.0.4', $adresseVue($declares), implode(',', $declares))
2. $this->assertSame('::ffff:10.0.0.4', $adresseVue([$plage], '::ffff:10.0.0.4'), $plage)
3. $this->assertSame('203.0.113.7', $adresseVue(['10.0.0.4']))
4. $this->assertSame('203.0.113.7', $adresseVue(['10.0.0.0/8']))
5. $this->assertSame('203.0.113.7', $adresseVue(['2a01:e0a::/32'], '2a01:e0a::1'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_temoin_de_poste_envoye_en_tableau_compte_comme_un_temoin_absent`

- **Ligne** : 420
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `compteAuMotDePasseIdentifiant()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/app/login')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
4. $this->assertNotNull($temoinDeSession)
5. ->assertOk()
6. $this->assertSame(Connexion::MESSAGE_ECHEC.' '.Connexion::MESSAGE_POSTE, $this->erreurDeConnexion($refus))
7. $this->assertGuest()
8. ->assertOk()
9. $this->assertAuthenticatedAs($prudent)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_mandataire_declare_aucun_x_forwarded_for_n_est_cru_meme_sur_laravel_cloud_forge_ou_vapor`

- **Ligne** : 448
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`
- **Entrée à créer** : `tests/Feature/Societe/ConnexionParIdentifiantTest` · `test_sans_mandataire_declare_aucun_x_forwarded_for_n_est_cru_meme_sur_laravel_cloud_forge_ou_vapor` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/app/login')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. ->assertOk()
4. $this->assertSame(Connexion::MESSAGE_ECHEC, $this->erreurDeConnexion($essayer($connexion, $hote, $saisie, $rang)), "{$hote}, essai {$rang}")
5. $this->assertSame(LimitationDesConnexions::message(60), $this->erreurDeConnexion($essayer($connexion, $hote, $saisie, 99)), $hote)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_de_membre_n_ouvre_que_son_magasin`

- **Ligne** : 482
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_administrateur_voit_l_identifiant_par_un_geste_inscrit`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter((string) $vendeur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `$this->get(FactureResource::getUrl('index', tenant: $magasin))` ; `$this->get(FactureResource::getUrl('index', tenant: $autre))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertSame([(int) $magasin->id], $vendeur->getTenants(Filament::getPanel('app'))->modelKeys())
4. $this->assertFalse($vendeur->canAccessTenant($autre))
5. ->assertOk()
6. ->assertNotFound()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_se_souvenir_de_moi_ne_vaut_que_pour_le_proprietaire`

- **Ligne** : 500
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`
- **Entrée à créer** : `tests/Feature/Societe/ConnexionParIdentifiantTest` · `test_se_souvenir_de_moi_ne_vaut_que_pour_le_proprietaire` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter((string) $vendeur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI, seSouven…` ; `$this->seConnecter($proprietaire->email, 'password', seSouvenir: true)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertNull(Cookie::queued($rappel))
4. $this->assertNull($vendeur->refresh()->remember_token)
5. ->assertHasNoErrors()
6. $this->assertNotNull(Cookie::queued($rappel))
7. $this->assertNotNull($proprietaire->refresh()->remember_token)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cookie_de_rappel_d_un_compte_qui_n_est_plus_proprietaire_n_ouvre_rien`

- **Ligne** : 522
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->withCookie($rappel, $compte->id.'|jeton-de-rappel-du-compte|'.$compte->getAuthPassword())` ; `->check()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $reponse->assertOk()
3. $reponse->assertRedirect()
4. $this->assertSame($ouvre, auth()->check(), $compte->name)
5. $this->assertNull(auth()->getProvider()->retrieveByToken($vendeur->id, 'jeton-de-rappel-du-compte'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mot_de_passe_egal_a_l_identifiant_n_ouvre_le_compte_que_depuis_un_poste_reconnu_du_magasin`

- **Ligne** : 548
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_identifiant_pour_mot_de_passe_seulement_sur_un_poste_reconnu`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `compteAuMotDePasseIdentifiant()`, `membre()`, `responsable()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant, postes: $temoin)` ; `$this->seConnecter($identifiant, $identifiant, postes: $poste)` ; `$this->seConnecter((string) $prudent->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `Livewire::test(ListPostesReconnus::class)` ; `->callAction('reconnaitre', ['nom' => 'Caisse 1'])` ; `app(PostesReconnus::class)` ; `$this->get(PosteReconnuResource::getUrl('index', tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertSame(['Caisse 1', (int) $responsable->id], [$reconnu->nom, (int) $reconnu->reconnu_par])
4. $this->assertSame([Connexion::MESSAGE_ECHEC.' '.Connexion::MESSAGE_POSTE], $this->seConnecter($identifiant, $identifiant, postes: $temoin)->errors()->get('data.login'))
5. $this->assertGuest()
6. ->assertHasNoErrors()
7. $this->assertAuthenticatedAs($vendeur)
8. ->assertHasNoErrors()
9. $this->assertAuthenticatedAs($prudent)
10. ->assertHasErrors('data.login')
11. $this->assertGuest()
12. ->assertForbidden()
13. $this->assertThrows(fn () => app(PostesReconnus::class)->reconnaitre($prudent, $magasin, 'Mon téléphone', request()), AuthorizationException::class)
14. $this->assertThrows(fn () => app(PostesReconnus::class)->reconnaitre($this->administrateur($magasin, null, AutorisationsSociete::toutes(), self::toutesCellesDUnCompteDeLaSociete()), $magasin, 'Poste', request()), AuthorizationException::class)
15. $this->assertSame(2, PosteReconnu::withoutGlobalScopes()->count())
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_poste_se_retire_depuis_la_liste_des_postes_du_magasin`

- **Ligne** : 588
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_identifiant_pour_mot_de_passe_seulement_sur_un_poste_reconnu`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListPostesReconnus::class)` ; `->callTableAction('retirer', $reconnu)` ; `app(PostesReconnus::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. ->assertNotified('Le poste est retiré.')
4. $this->assertTrue($reconnu->estRetire())
5. $this->assertSame((int) $proprietaire->id, (int) $reconnu->retire_par)
6. $this->assertThrows(fn () => app(PostesReconnus::class)->retirer($proprietaire, $reconnu), LogicException::class, 'Ce poste est déjà retiré.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_un_administrateur_ou_un_collaborateur_choisit_son_mot_de_passe_avant_d_agir`

- **Ligne** : 616
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_mot_de_passe_du_vendeur_n_expire_pas`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `compteAuMotDePasseIdentifiant()`, `ouvrirUnCabinet()`, `lierLeCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant, postes: $poste)` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $magasin->societe, ['name' => 'Alice Admin'], null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), [])` ; `$this->get(FactureResource::getUrl('index', tenant: $magasin))` ; `Livewire::test(ChoisirSonMotDePasse::class)` ; `->fillForm(['password' => $identifiant, 'passwordConfirmation' => $identifiant])` ; `->call('choisir')` ; `->fillForm(['password' => self::MOT_DE_PASSE_CHOISI, 'passwordConfirmation' => self::MOT_DE_PASSE_CHOISI])` ; `$this->lierLeCabinet($cabinet, $magasin)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (22) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertAuthenticatedAs($compte)
4. $this->assertTrue($compte->refresh()->doitChoisirSonMotDePasse(), $compte->name)
5. ->assertRedirect(route('filament.app.choisir-son-mot-de-passe'))
6. ->assertHasErrors(['data.password'])
7. ->assertHasNoErrors()
8. $this->assertFalse($compte->refresh()->mot_de_passe_est_l_identifiant, $compte->name)
9. ->assertOk()
10. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
11. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
12. $this->assertSame([Connexion::MESSAGE_ECHEC.' '.Connexion::MESSAGE_POSTE], $this->seConnecter($identifiant, $identifiant, postes: $poste)->errors()->get('data.login'))
13. $this->assertGuest()
14. ->assertHasNoErrors()
15. $this->assertAuthenticatedAs($collaborateur)
16. $this->assertFalse($collaborateur->refresh()->doitChoisirSonMotDePasse())
17. ->assertOk()
18. ->assertHasNoErrors()
19. $this->assertFalse($vendeur->refresh()->doitChoisirSonMotDePasse())
20. ->assertOk()
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dans_l_espace_de_la_societe_toute_page_mene_au_choix_du_mot_de_passe_qui_s_y_ouvre`

- **Ligne** : 672
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_premier_mot_de_passe_est_l_identifiant_jamais_envoye`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant, postes: $poste)`.
- **Geste** : `app(CreerAdministrateurAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, ['name' => 'Alice Admin'], null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivi…` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $magasin->societe))` ; `$this->get(route('filament.societe.choisir-son-mot-de-passe'))` ; `Livewire::test(ChoisirSonMotDePasse::class)` ; `->fillForm(['password' => self::MOT_DE_PASSE_CHOISI, 'passwordConfirmation' => self::MOT_DE_PASSE_CHOISI])` ; `->call('choisir')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. ->assertRedirect(route('filament.societe.choisir-son-mot-de-passe'))
4. ->assertOk()
5. ->assertHasNoErrors()
6. ->assertRedirect(TableauDeBord::getUrl(panel: 'societe', tenant: $magasin->societe))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_premier_mot_de_passe_choisi_a_la_connexion_porte_l_asterisque_des_champs_obligatoires`

- **Ligne** : 697
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_premier_mot_de_passe_est_l_identifiant_jamais_envoye`
- **Données de départ** : aides : `ouvrirUneSociete()`, `compteAuMotDePasseIdentifiant()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant, postes: $poste)`.
- **Geste** : `Livewire::test(ChoisirSonMotDePasse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertMatchesRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ « {$libelle} » ne porte pas l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
4. $this->assertStringContainsString(e($libelle), $html, "Le champ « {$libelle} » n'est pas sur la page.") ⟵ TestCase::assertAsterisquesDesChamps()
5. $this->assertDoesNotMatchRegularExpression('/'.preg_quote(e($libelle), '/').$asterisque.'/u', $html, "Le champ facultatif « {$libelle} » porte l'astérisque des champs obligatoires.") ⟵ TestCase::assertAsterisquesDesChamps()
6. $this->assertAsterisquesDesChamps($page->html(), ['Votre nouveau mot de passe', 'Confirmez-le'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_choix_s_ouvre_et_un_mot_de_passe_choisi_ailleurs_leve_l_exigence_de_la_session`

- **Ligne** : 715
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_mot_de_passe_du_vendeur_n_expire_pas`
- **Données de départ** : aides : `ouvrirUneSociete()`, `compteAuMotDePasseIdentifiant()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant, postes: $poste)`.
- **Geste** : `$this->get(route('filament.app.choisir-son-mot-de-passe'))` ; `$this->get(FactureResource::getUrl('index', tenant: $magasin))` ; `Livewire::test(ChoisirSonMotDePasse::class)` ; `->fillForm(['password' => self::MOT_DE_PASSE_CHOISI, 'passwordConfirmation' => self::MOT_DE_PASSE_CHOISI])` ; `->call('choisir')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. ->assertOk()
4. ->assertRedirect(route('filament.app.choisir-son-mot-de-passe'))
5. ->assertHasNoErrors()
6. $this->assertFalse($responsable->refresh()->doitChoisirSonMotDePasse())
7. ->assertOk()
8. $this->assertFalse(session()->has(ExigerSonPropreMotDePasse::A_LA_CONNEXION))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_promu_choisit_son_mot_de_passe_a_sa_connexion_suivante`

- **Ligne** : 744
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PremierMotDePasseTest` · `test_premier_mot_de_passe_est_l_identifiant_jamais_envoye`
- **Données de départ** : aides : `ouvrirUneSociete()`, `compteAuMotDePasseIdentifiant()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant, postes: $poste)`.
- **Geste** : `$this->get(FactureResource::getUrl('index', tenant: $magasin))` ; `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Responsable)` ; `Livewire::test(ChoisirSonMotDePasse::class)` ; `->fillForm(['password' => self::MOT_DE_PASSE_CHOISI, 'passwordConfirmation' => self::MOT_DE_PASSE_CHOISI])` ; `->call('choisir')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
4. ->assertOk()
5. $this->assertTrue($vendeur->refresh()->doitChoisirSonMotDePasse())
6. ->assertOk()
7. ->assertOk()
8. ->assertHasNoErrors()
9. $this->assertAuthenticatedAs($vendeur)
10. ->assertRedirect(route('filament.app.choisir-son-mot-de-passe'))
11. ->assertForbidden()
12. ->assertHasNoErrors()
13. ->assertRedirect()
14. ->assertOk()
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
