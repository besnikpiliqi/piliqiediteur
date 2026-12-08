# `tests/Feature/Filament/CartesDesNotificationsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (14)
- **Objet** : Écrans du socle : établissement, équipe, notifications, panneaux.
- **Tests** : 14 ; **assertions** (développées dans les aides) : 91 ; sorts : adapter 14

## `test_une_notification_non_lue_arrivee_pendant_que_la_page_est_ouverte_se_montre_une_seule_fois`

- **Ligne** : 49
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()`, `ouvrirLaPageDansLaMemeSession()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('regarder')` ; `$this->ouvrirLaPageDansLaMemeSession()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $page->assertDontSeeHtml('class="piliqi-carte"')
3. $this->assertSame(['Devis DEV-EPICERIE-2026-000002 accepté en ligne'], $this->titresDesCartes($page->call('regarder')))
4. $this->assertSame([], $this->titresDesCartes($page->call('regarder')))
5. $this->assertSame([], $this->titresDesCartes($this->ouvrirLaPageDansLaMemeSession()->call('regarder')))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_notification_arrivee_dans_la_seconde_du_passage_se_montre_au_passage_suivant`

- **Ligne** : 62
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('regarder')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->titresDesCartes($page->call('regarder')))
3. $this->assertSame(['Stock bas : Câble tressé'], $this->titresDesCartes($page->call('regarder')))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_notification_deja_lue_ne_se_montre_pas`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Notifications/NotificationsTest` · `test_notification_lue_par_son_seul_destinataire`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('regarder')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->titresDesCartes($page->call('regarder')))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_notification_d_un_autre_compte_ne_se_montre_pas`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Notifications/NotificationsTest` · `test_destinataires_des_notifications_de_la_societe`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('regarder')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->titresDesCartes($page->call('regarder')))
3. $this->assertNull($notification->fresh()?->read_at)
4. $this->assertNull($collegue->fresh()?->cartes_montrees_jusqu_au)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_a_l_ouverture_d_une_session_une_seule_carte_se_montre_la_plus_recente`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('regarder')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Troisième'], $this->titresAuChargement($page))
3. $this->assertSame([], $this->titresDesCartes($page->call('regarder')))
4. $this->assertSame(3, $this->vendeur->unreadNotifications()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_chargement_d_une_page_les_cartes_s_empilent_la_plus_recente_en_haut`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()`, `ouvrirLaPageDansLaMemeSession()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `$this->ouvrirLaPageDansLaMemeSession()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Deuxième', 'Première'], $this->titresAuChargement($this->ouvrirLaPageDansLaMemeSession()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_carte_montree_ne_revient_pas_apres_une_nouvelle_session`

- **Ligne** : 123
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `$this->ouvrirLaPage($this->vendeur->fresh() ?? $this->vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Accès redonné'], $this->titresAuChargement($this->ouvrirLaPage($this->vendeur)))
3. $this->assertSame([], $this->titresAuChargement($this->ouvrirLaPage($this->vendeur->fresh() ?? $this->vendeur)))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_plus_trois_cartes_se_montrent_a_la_fois_les_plus_recentes`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('regarder')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Trois', 'Quatre', 'Cinq'], $this->titresDesCartes($page->call('regarder')))
3. $this->assertSame([], $this->titresDesCartes($page->call('regarder')))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_carte_montree_ne_change_rien_aux_notifications_de_la_cloche`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('regarder')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Devis accepté en ligne'], $this->titresDesCartes($page->call('regarder')))
3. $this->assertSame($avant, DatabaseNotification::query()->orderBy('created_at')->get()->map->getAttributes()->all())
4. $this->assertSame(2, $this->vendeur->unreadNotifications()->count())
5. $this->assertNull($deja->fresh()?->read_at)
6. $this->assertNull($nouvelle->fresh()?->read_at)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_de_la_carte_marque_sa_notification_comme_lue_par_la_cloche_et_rien_d_autre`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('marquerCommeLue', $sienne->getKey())` ; `->call('marquerCommeLue', $celleDuCollegue->getKey())` ; `->call('marquerCommeLue', 'pas-un-identifiant')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $this->assertNotNull($sienne->fresh()?->read_at)
4. $this->assertNull($autre->fresh()?->read_at)
5. $this->assertNull($celleDuCollegue->fresh()?->read_at)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_carte_porte_l_icone_le_titre_le_texte_nettoye_et_le_bouton_de_la_notification`

- **Ligne** : 183
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirLaPage()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->ouvrirLaPage($this->vendeur)` ; `->call('regarder')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('Accès redonné', $carte)
3. $this->assertStringContainsString('<b>en gras</b>', $carte)
4. $this->assertStringNotContainsString('<script>', $carte)
5. $this->assertStringContainsString('href="https://piliqi.test/app/equipe"', $carte)
6. $this->assertStringContainsString('x-on:click="markAsRead()"', $carte)
7. $this->assertStringContainsString('fi-no-notification-icon', $carte)
8. $this->assertStringContainsString('notification: \''.$notification->getKey().'\'', $carte)
9. $this->assertStringNotContainsString('data-carte="'.$notification->getKey().'"', $carte)
10. $this->assertStringContainsString('duree: 8000', $carte)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_cartes_se_montrent_dans_l_espace_de_la_societe_et_dans_celui_du_cabinet`

- **Ligne** : 202
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Notifications/NotificationsTest` · `test_destinataires_des_notifications_de_la_societe`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()`, `ouvrirUnCabinet()`, `collaborateur()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CartesDesNotifications::class)` ; `->call('regarder')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(['Nomination d\'un responsable'], $this->titresDesCartes($societe->call('regarder')))
5. $this->assertSame(['Nouveau client confié'], $this->titresDesCartes($espaceDuCabinet->call('regarder')))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_de_deux_onglets_qui_regardent_en_meme_temps_un_seul_montre_la_carte`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CartesAMontrer::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertCount(1, $montrees)
3. $this->assertCount(0, $aussi)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_page_d_un_panneau_monte_les_cartes_au_rythme_de_la_cloche`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; `$this->travel(1)` ; comptes : `$this->actingAs($this->vendeur)`.
- **Geste** : `$this->get('/app/'.$this->magasin->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('wire:poll.12s="regarder"', false)
4. ->assertSee('css/app/cartes-des-notifications.css', false)
5. ->assertSee('Alpine.data(\'carteDeNotification\'', false)
6. $this->assertFileEquals(resource_path('css/cartes-des-notifications.css'), public_path('css/app/cartes-des-notifications.css'))
7. $this->assertSame('12s', CartesDesNotifications::intervalle())
8. $this->assertSame('1s', CartesDesNotifications::intervalle())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
