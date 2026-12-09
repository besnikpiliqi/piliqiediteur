# `tests/Feature/Demonstration/BandeauVousEtesTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (17)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 17 ; **assertions** (développées dans les aides) : 170 ; sorts : retirer 17

## `test_choisissez_qui_vous_etes_montre_les_seuls_comptes_de_la_societe_le_proprietaire_en_premier`

- **Ligne** : 58
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $page->assertOk()
5. ->assertSeeInOrder(['Commencer en tant que propriétaire', 'La société', 'Propriétaire', 'Les Halles', 'Camille Laurent', 'Inès Garcia', 'La République', 'Sarah Petit'])
6. ->assertSee('K7M2QD')
7. ->assertSee('Mot de passe de démonstration')
8. ->assertSee((string) Copie::on('demo_admin')->whereKey($copie->id)->sole()->modele?->mot_de_passe)
9. ->assertSee('Ne saisissez pas de vraies données de vos clients')
10. ->assertSee('changez le régime de TVA dans les paramètres fiscaux de la société')
~~~~~

## `test_la_copie_d_un_cabinet_ne_montre_jamais_un_compte_d_un_client_et_refuse_d_y_passer`

- **Ligne** : 74
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $page->assertOk()
5. ->assertSee('Claire Martin')
6. ->assertSee('Paul Lefèvre')
7. ->assertSee('Le cabinet', false)
8. ->assertDontSee($client->name)
9. ->assertDontSee('changez le régime de TVA')
10. $refus->assertRedirect('/choisir')
11. $this->assertSame(ChangerDeCompteAction::REFUS_COMPTE_INCONNU, self::refusDuChangement($refus))
12. $this->assertGuest()
~~~~~

## `test_un_clic_change_de_compte_sans_mot_de_passe_par_le_vrai_chemin_d_une_connexion`

- **Ligne** : 91
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $reponse->assertRedirect()
5. $this->assertAuthenticatedAs($vendeuse)
6. $panneau->assertOk()
7. ->assertSee('data-bandeau-de-la-demonstration', false)
8. ->assertSee('Vous êtes : <strong>Inès Garcia</strong>', false)
9. ->assertRedirect()
10. $this->assertAuthenticatedAs($responsable)
11. $this->assertSame([CodeEvenement::OuvertureDeSession->value, CodeEvenement::FinDeSession->value], $evenements, 'La vendeuse ouvre sa session dans son magasin (JET 80), puis le changement de compte la ferme (JET 40).')
12. $this->assertSame([(int) $vendeuse->getKey(), (int) $responsable->getKey()], $audit, 'Chaque changement s\'inscrit au journal d\'audit de la société fictive, comme une connexion.')
13. $this->assertSame((int) $responsable->getKey(), Temoin::on('demo_admin')->where('copie_id', $copie->id)->whereNull('retire_le')->sole()->compte_choisi)
~~~~~

## `test_un_compte_forge_retire_ou_suspendu_est_refuse_en_francais`

- **Ligne** : 129
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $reponse->assertRedirect('/choisir')
5. $this->assertSame($refus, self::refusDuChangement($reponse))
6. $this->assertGuest()
7. $page->assertSee('Élodie Fabre')
8. ->assertSee('(compte suspendu)')
9. ->assertDontSee('Sarah Petit')
~~~~~

## `test_un_compte_suspendu_ne_porte_qu_une_mention_dans_la_page_et_dans_le_menu`

- **Ligne** : 157
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertOk()
5. $this->assertIsString($contenu)
6. $this->assertSame(1, substr_count($contenu, '(compte suspendu)'), 'La page dit une fois que le compte est suspendu.')
7. $this->assertSame(1, substr_count($contenu, '— compte suspendu'), 'Le menu du bandeau le dit une fois.')
8. $this->assertSame(2, substr_count($contenu, 'compte suspendu'), 'Aucune autre mention de la suspension : ni dans le libellé du rôle, ni ailleurs.')
~~~~~

## `test_aucun_libelle_de_role_du_semis_ne_repete_la_mention_d_etat_de_la_vue`

- **Ligne** : 178
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame('Vendeur', $libelles['Yanis Morel'])
3. $this->assertStringNotContainsStringIgnoringCase('compte suspendu', $libelle, "Le libellé de {$nom} dit déjà ce que la vue ajoute.")
4. $this->assertStringNotContainsStringIgnoringCase('compte retiré', $libelle, "Le libellé de {$nom} dit déjà ce que la vue ajoute.")
~~~~~

## `test_un_compte_cree_dans_la_copie_entre_au_bandeau_a_la_fin_de_son_groupe`

- **Ligne** : 198
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle($proprietaire, $halles, ['name' => 'Nora Benoît'], RoleMagasin::Vendeur)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertOk()
5. ->assertSeeInOrder(['Les Halles', 'Élodie Fabre', 'Nora Benoît', 'Vendeur', 'La République', 'Sarah Petit'])
6. ->assertRedirect()
7. $this->assertAuthenticatedAs($cree)
~~~~~

## `test_sans_temoin_le_bandeau_et_ses_pages_repondent_introuvable_et_quitter_retire_le_temoin`

- **Ligne** : 217
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($adresse)` ; `$this->post('/demonstration/changer-de-compte', ['compte' => $responsable->getKey()])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertNotFound()
3. ->assertNotFound()
4. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
5. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
6. ->assertRedirect()
7. $quitter->assertOk()
8. ->assertSee('Vous avez quitté la démonstration')
9. ->assertSee('Votre lien marche toujours jusqu\'au', false)
10. $this->assertGuest()
11. $this->assertNotNull(Temoin::on('demo_admin')->where('copie_id', $copie->id)->sole()->retire_le)
12. ->assertNotFound()
~~~~~

## `test_bonjour_dit_le_role_choisi_suivi_de_demonstration_et_la_visite_suivante_rouvre_ce_compte`

- **Ligne** : 237
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (17) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertOk()
5. ->assertSee('Bonjour Inès Garcia')
6. ->assertSee('Les Halles (démonstration)')
7. $this->assertGuest()
8. $rouverte->assertRedirect($accueil)
9. $this->assertAuthenticatedAs($vendeuse)
10. $deNouveauParLeLien->assertOk()
11. ->assertJson(['aller' => '/choisir'])
12. $this->assertNull($deNouveauParLeLien->getCookie(TemoinsDesVisites::nom(), false), 'Le navigateur garde son témoin de cette copie : la visite suivante rouvre le compte choisi.')
13. $this->assertSame(1, Temoin::on('demo_admin')->where('copie_id', $copie->id)->count())
14. ->assertOk()
15. ->assertSee('Choisissez qui vous êtes')
16. $this->assertGuest()
17. $this->assertNull(Temoin::on('demo_admin')->where('copie_id', $copie->id)->sole()->compte_choisi, 'Un compte suspendu depuis ne se rouvre pas : le choix est effacé.')
~~~~~

## `test_le_message_de_la_copie_ne_se_montre_qu_une_fois_par_temoin`

- **Ligne** : 266
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
5. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
6. ->assertOk()
7. ->assertSee('PILIQI a été mis à jour le 20/11/2026. Votre démonstration repart de la société fictive de départ, avec les nouveautés. Votre lien reste le même.')
8. ->assertOk()
9. ->assertDontSee('PILIQI a été mis à jour')
10. ->assertOk()
11. ->assertSee('PILIQI a été mis à jour le 20/11/2026')
~~~~~

## `test_les_regles_du_vrai_logiciel_tiennent_pour_chaque_compte_choisi`

- **Ligne** : 280
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $halles, MotifFermeture::Temporaire, 'pas-le-bon-mot-de-passe')` ; `->handle($proprietaire, $halles, MotifFermeture::Temporaire, $motDePasse)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertRedirect()
5. ->assertStatus($statut)
6. ->assertRedirect()
7. $this->assertAuthenticatedAs($proprietaire)
8. ->assertForbidden()
9. $this->fail('Un geste qui redemande le mot de passe refuse un faux mot de passe, dans la copie comme au réel.')
10. $this->assertFalse($halles->fresh()?->estFerme())
11. $this->assertTrue($halles->fresh()?->estFerme(), 'Le mot de passe de démonstration du modèle est celui de chaque compte du bandeau.')
~~~~~

## `test_chaque_role_autorise_cree_des_comptes_comme_en_vrai_et_un_role_non_autorise_est_refuse`

- **Ligne** : 317
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($vendeuse, $halles, ['name' => 'Refusé Toujours'], RoleMagasin::Vendeur)` ; `->handle($responsable, $halles, ['name' => 'Léo Martin'], RoleMagasin::Vendeur)` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $societe, ['name' => 'Agathe Roux'], null, [], [])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->fail('Une vendeuse ne crée aucun compte, dans la copie comme au réel.')
5. $this->assertFalse(User::query()->where('name', 'Refusé Toujours')->exists())
6. $this->assertMatchesRegularExpression('/^\d{8}$/', (string) $identifiant, 'Le compte créé reçoit son identifiant de 8 chiffres, tiré dans la copie.')
7. ->assertOk()
8. ->assertSeeInOrder(['La société', 'Agathe Roux', 'Les Halles', 'Léo Martin', 'La République'])
9. ->assertRedirect()
10. $this->assertAuthenticatedAs($administrateur)
~~~~~

## `test_un_administrateur_autorise_nomme_un_responsable_et_les_roles_non_autorises_sont_refuses`

- **Ligne** : 358
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $societe, ['name' => 'Agathe Roux'], null, PermissionRegistry::modeleDeLAdministrateur($societe->type_activite), [Autorisatio…` ; `->handle($proprietaire, $societe, ['name' => 'Bastien Roy'], null, PermissionRegistry::modeleDeLAdministrateur($societe->type_activite), [])` ; `app(DeclarerSonExpertComptableAction::class)` ; `->handle($proprietaire, $societe, [ 'siren' => FauxRepertoireSirene::SIREN_CABINET, 'name' => 'Nadia Benali', 'email' => 'nadia.benali@cabinet.exempl…` ; `app(CreerMembreAction::class)` ; `->handle(User::query()->findOrFail($auteur->getKey()), $halles, ['name' => 'Refusé Toujours'], $role)` ; `->handle(User::query()->findOrFail($autorise->getKey()), $halles, ['name' => 'Rose Lemaire'], RoleMagasin::Responsable)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->fail("La création par {$qui} aurait dû être refusée, comme au réel.")
5. $this->assertFalse(User::query()->where('name', 'Refusé Toujours')->exists(), "Aucun compte n'est créé par {$qui}.")
6. ->assertOk()
7. ->assertSeeInOrder(['La société', 'Agathe Roux', 'Bastien Roy', 'Les Halles', 'Élodie Fabre', 'Rose Lemaire', 'Responsable', 'La République', 'Le comptable', 'Nadia Benali', 'Expert-comptable déclaré'])
8. ->assertDontSee('Refusé Toujours')
9. ->assertRedirect()
10. $this->assertAuthenticatedAs($nomme)
~~~~~

## `test_un_collaborateur_cree_dans_la_copie_d_un_cabinet_entre_a_la_fin_du_groupe_du_cabinet`

- **Ligne** : 410
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerCollaborateurAction::class)` ; `->handle($cabinet->proprietaire()->firstOrFail(), $cabinet, ['name' => 'Hélène Faure'])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertOk()
5. $page->assertSeeInOrder(['Le cabinet', 'Propriétaire du cabinet', 'Paul Lefèvre', 'Hélène Faure', 'Collaborateur'])
6. $this->assertStringNotContainsString('Épicerie Lemoine', (string) $page->getContent(), 'Aucun compte d\'un client.')
7. ->assertRedirect()
8. $this->assertAuthenticatedAs($cree)
~~~~~

## `test_le_bandeau_lit_le_role_actuel_et_commencer_en_tant_que_proprietaire_ouvre_le_nouveau_proprietaire`

- **Ligne** : 436
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($ancien, User::query()->where('name', 'Inès Garcia')->sole(), RoleMagasin::Responsable)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($repreneur, $this->demanderLaTransmission($ancien, $repreneur, $motDePasse), self::MOT_DE_PASSE_CHOISI)` ; `$this->demanderLaTransmission($ancien, $repreneur, $motDePasse)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->assertSame(RoleSociete::Proprietaire, $nouveau->role_societe)
5. ->assertOk()
6. $this->assertSame(1, preg_match('/<input type="hidden" name="compte" value="(\d+)">\s*<button[^>]*data-commencer-en-tant-que-proprietaire/', $html, $bouton))
7. $this->assertSame((string) $nouveau->getKey(), $bouton[1], '« Commencer en tant que propriétaire » ouvre le propriétaire actuel.')
8. $page->assertSeeInOrder(['La société', $ancien->name, 'Administrateur', 'Margaux Perrin', 'Propriétaire', 'Les Halles', 'Camille Laurent', 'Inès Garcia', 'Responsable'])
9. $this->assertSame(0, preg_match('/Inès Garcia<\/strong> — Vendeuse/', $html), 'La vendeuse nommée responsable n\'est plus « Vendeuse ».')
10. $this->assertSame(0, preg_match('/'.preg_quote($ancien->name, '/').'<\/strong> — Propriétaire/', $html), 'L\'ancien propriétaire ne l\'est plus.')
11. ->assertRedirect()
12. $this->assertAuthenticatedAs($nouveau)
~~~~~

## `test_un_compte_cree_dans_la_copie_n_ouvre_jamais_le_site_reel`

- **Ligne** : 475
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle($responsable, $halles, ['name' => 'Léo Martin'], RoleMagasin::Vendeur)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('Le site réel aurait dû refuser la base d\'une copie.')
3. $this->assertStringContainsString('est marquée « demonstration »', $refus->getMessage())
4. $this->assertMatchesRegularExpression('/^\d{8}$/', $identifiant)
5. $this->assertNull($this->dansLaCopie($autre, fn (): ?User => User::query()->where('name', 'Léo Martin')->first()), 'Le compte n\'existe que dans sa copie.')
6. $this->assertFalse(DB::connection('demo_admin')->table($table)->get()->contains(fn (object $ligne): bool => str_contains((string) json_encode($ligne), $identifiant)), "L'identifiant n'est écrit nulle part au registre ({$table}).")
~~~~~

## `test_ni_adresse_ip_ni_navigateur_ne_s_enregistrent_dans_une_copie`

- **Ligne** : 517
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `compte()` ; horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertOk()
5. $this->assertSame(1, $traces['audit'], 'La connexion depuis le bandeau est au journal d\'audit…')
6. $this->assertSame(1, $traces['jet'], '… et l\'ouverture de session au journal des événements…')
7. $this->assertSame(0, $traces['traces_audit'], '… sans adresse IP ni navigateur (C.17).')
8. $this->assertSame(0, $traces['traces_evenements'])
9. $this->assertGreaterThan(0, $traces['sessions'], 'Les sessions de la copie sont dans sa base…')
10. $this->assertSame(0, $traces['sessions_tracees'], '… sans adresse IP ni navigateur.')
~~~~~
