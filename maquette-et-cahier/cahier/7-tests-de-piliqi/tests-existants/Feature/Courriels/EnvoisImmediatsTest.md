# `tests/Feature/Courriels/EnvoisImmediatsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (6)
- **Objet** : Envoi des e-mails.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 35 ; sorts : adapter 5, garder 1

## `test_l_inscription_dit_que_son_lien_n_est_pas_parti`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Entrée à créer** : `tests/Feature/Courriels/EnvoisImmediatsTest` · `test_l_inscription_dit_que_son_lien_n_est_pas_parti` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SERVEUR_MUET`.
- **Geste** : `Livewire::test(InscriptionSociete::class)` ; `->fillForm(['siren' => SocieteFactory::sirenFictif(), 'type_activite' => TypeDActivite::Commerce->value, 'email' => 'nouvelle@exemple.fr', 'password'…` ; `->call('register')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. ->assertNotified(self::SERVEUR_MUET)
2. ->assertSet('demandeEnvoyee', false)
3. $this->assertSame(0, DemandeInscription::query()->count())
4. Log::shouldHaveReceived('critical')->withArgs(fn (string $message): bool => $message === 'L\'e-mail de confirmation n\'est pas parti : le serveur d\'envoi ne répond pas.')->once()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_mot_de_passe_oublie_repond_comme_toujours_quand_le_lien_ne_part_pas`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(DemandeDeLien::class)` ; `->fillForm(['email' => 'patron@boutique.test'])` ; `->call('request')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified(DemandeDeLien::REPONSE)
3. Log::shouldHaveReceived('critical')->withArgs(fn (string $message): bool => $message === 'L\'e-mail de la notification LienPourChoisirSonMotDePasse n\'est pas parti : le serveur d\'envoi ne répond pas.')->once()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_invitation_d_un_cabinet_dit_que_son_e_mail_n_est_pas_parti`

- **Ligne** : 105
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_plafonds_du_cabinet`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'dirigeant@entreprise.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'dirigeant@entreprise.test', self::MOT_DE_PASSE_CHOISI), CourrielNonParti::class, $attendu)
4. $this->assertSame(1, InvitationCabinet::query()->withoutGlobalScopes()->where('siren', $siren)->count())
5. $this->assertSame($attendu, $avis->data['body'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_demande_de_rattachement_reste_enregistree_quand_son_e_mail_ne_part_pas`

- **Ligne** : 124
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, (string) $magasin->societe->siren, 'dirigeant@client.test', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(InviterUneEntrepriseAction::class)->handle($this->proprietaireDuCabinet($cabinet), $cabinet, (string) $magasin->societe->siren, 'dirigeant@client.test', self::MOT_DE_PASSE_CHOISI), CourrielNonParti::class, "L'e-mail de la demande de rattachement pour le SIREN {$magasin->societe->siren} n'est pas parti : le serveur d'envoi ne répond pas. La demande reste enregistrée et s'affiche dans l'espace du propriétaire de la société.",)
5. $this->assertSame('Demande d\'un cabinet comptable', $this->proprietaireDe($magasin)->notifications()->sole()->data['title'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_invitation_a_creer_un_espace_de_cabinet_n_est_pas_inscrite_quand_elle_ne_part_pas`

- **Ligne** : 143
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(InviterSonCabinetACreerSonEspaceAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, 'expert@cabinet.test')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(InviterSonCabinetACreerSonEspaceAction::class)->handle($this->proprietaireDe($magasin), $magasin->societe, 'expert@cabinet.test'), CourrielNonParti::class, 'L\'e-mail d\'invitation n\'est pas parti : le serveur d\'envoi ne répond pas. Réessayez dans quelques minutes.',)
3. $this->assertSame(0, EntreeAudit::query()->withoutGlobalScopes()->where('action', ActionAuditee::EspaceCabinetSuggere->value)->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avis_par_e_mail_qui_ne_part_pas_reste_dans_la_cloche`

- **Ligne** : 161
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new AvisDeLEquipe($magasin->societe, 'Accès redonné', 'Un accès a été redonné.', parCourriel: true))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('Accès redonné', $proprietaire->notifications()->sole()->data['title'])
3. Log::shouldHaveReceived('critical')->withArgs(fn (string $message): bool => $message === 'L\'e-mail de la notification AvisDeLEquipe n\'est pas parti : le serveur d\'envoi ne répond pas.')->once()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
