# `tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (7)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 66 ; sorts : retirer 7

## `test_aucun_transport_reseau_et_chaque_e_mail_s_ecrit_dans_la_societe_d_ou_il_part`

- **Ligne** : 36
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertInstanceOf(TransportDeLaDemonstration::class, Mail::mailer('demonstration')->getSymfonyTransport())
3. $this->assertSame('demonstration', config('mail.default'))
4. $this->assertCount(1, $courriels, 'L\'avis par e-mail du modèle est dans la copie.')
5. $this->assertStringContainsString('Première connexion', $courriels[0]['objet'])
6. $this->assertSame($societe, $courriels[0]['societe_id'], 'L\'avis d\'une notification se range dans la société du compte qui le reçoit.')
~~~~~

## `test_tout_compte_de_la_copie_voit_les_e_mails_de_sa_societe_dans_un_cadre_isole`

- **Ligne** : 50
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerDansLaCopie($copie, '000000109', 'Votre facture FAC-HAL-2026-000001', '<html><head><title>Facture</title></head><body><p>Bonjour</p><a …` ; `$this->changerPour($copie, $temoin, $nom)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (23) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertRedirect('/choisir')
5. $this->assertGreaterThan(0, $compte, "{$nom} est un compte de la copie.") ⟵ CourrielsQuiSeraientPartisTest::changerPour()
6. ->assertRedirect() ⟵ CourrielsQuiSeraientPartisTest::changerPour()
7. $liste->assertOk()
8. ->assertSee('Votre facture FAC-HAL-2026-000001')
9. ->assertSee('client@exemple.test')
10. ->assertSee('data-bandeau-de-la-demonstration', false)
11. $fiche->assertOk()
12. $this->assertIsString($html)
13. $this->assertSame(1, preg_match('/<iframe[^>]*sandbox="([^"]*)"[^>]*srcdoc="([^"]*)"/', $html, $cadre), 'Le message se lit dans un cadre srcdoc isolé.')
14. $this->assertSame(CourrielsDeLaDemonstrationController::CADRE_ISOLE, $cadre[1])
15. $this->assertSame('allow-popups allow-popups-to-escape-sandbox', $cadre[1])
16. $this->assertStringNotContainsString('allow-scripts', $cadre[1])
17. $this->assertStringNotContainsString('allow-same-origin', $cadre[1])
18. $this->assertStringContainsString('&lt;head&gt;&lt;base target=&quot;_blank&quot;&gt;', $cadre[2], 'Un lien du message s\'ouvre dans un nouvel onglet.')
19. $piece->assertOk()
20. $this->assertSame('attachment; filename="FAC-HAL-2026-000001.pdf"', $piece->headers->get('Content-Disposition'), 'Une pièce se télécharge, jamais affichée.')
21. $this->assertSame('application/octet-stream', $piece->headers->get('Content-Type'))
22. $this->assertSame('%PDF-1.7 pièce de la démonstration', $piece->getContent())
23. ->assertNotFound()
~~~~~

## `test_jamais_les_e_mails_d_une_autre_societe_de_la_meme_base_ni_d_une_autre_copie`

- **Ligne** : 84
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerDansLaCopie($cabinet, '000000125', 'Message du client du cabinet', '<p>Client</p>')` ; `$this->envoyerDansLaCopie($commerce, '000000109', 'Message des Halles', '<p>Halles</p>')` ; `$this->changerPour($cabinet, $temoinDuCabinet, 'Paul Lefèvre')` ; `$this->changerPour($commerce, $temoinDuCommerce, 'Inès Garcia')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (17) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
5. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
6. $this->assertGreaterThan(0, $compte, "{$nom} est un compte de la copie.") ⟵ CourrielsQuiSeraientPartisTest::changerPour()
7. ->assertRedirect() ⟵ CourrielsQuiSeraientPartisTest::changerPour()
8. ->assertOk()
9. ->assertDontSee('Message du client du cabinet')
10. ->assertDontSee('Message des Halles')
11. $this->assertGreaterThan(0, $idDuClient)
12. ->assertNotFound()
13. $this->assertGreaterThan(0, $compte, "{$nom} est un compte de la copie.") ⟵ CourrielsQuiSeraientPartisTest::changerPour()
14. ->assertRedirect() ⟵ CourrielsQuiSeraientPartisTest::changerPour()
15. ->assertOk()
16. ->assertSee('Message des Halles')
17. ->assertDontSee('Message du client du cabinet')
~~~~~

## `test_une_piece_de_plus_de_dix_mo_est_gardee_sans_son_contenu`

- **Ligne** : 109
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerDansLaCopie($copie, '000000117', 'Gros envoi', '<p>Gros</p>', 'gros.pdf', str_repeat('A', TransportDeLaDemonstration::TAILLE_MAXIMALE_D…`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame([['nom' => 'gros.pdf', 'type' => 'application/pdf', 'taille' => TransportDeLaDemonstration::TAILLE_MAXIMALE_D_UNE_PIECE + 1, 'contenu' => null]], $pieces)
~~~~~

## `test_le_lien_du_mot_de_passe_d_un_expert_comptable_declare_dans_la_copie_parait_sur_la_page`

- **Ligne** : 119
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DeclarerSonExpertComptableAction::class)` ; `->handle($proprietaire, $societe, [ 'siren' => FauxRepertoireSirene::SIREN_CABINET, 'name' => 'Nadia Benali', 'email' => 'nadia.benali@cabinet.exempl…` ; `app(TenantContext::class)` ; `$this->changerPour($copie, $temoin, 'Inès Garcia')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertNotNull($courriel, 'L\'e-mail du lien du mot de passe de l\'expert-comptable déclaré ne part pas : il s\'écrit dans « E-mails qui seraient partis ».')
3. $this->assertSame($societe, (int) $courriel->societe_id)
4. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
5. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
6. $this->assertGreaterThan(0, $compte, "{$nom} est un compte de la copie.") ⟵ CourrielsQuiSeraientPartisTest::changerPour()
7. ->assertRedirect() ⟵ CourrielsQuiSeraientPartisTest::changerPour()
8. ->assertOk()
9. ->assertSee('nadia.benali@cabinet.exemple.test')
~~~~~

## `test_l_invitation_d_un_cabinet_envoyee_hors_de_tout_contexte_et_sans_compte_connecte_s_ecrit_chez_le_cabinet`

- **Ligne** : 149
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($cabinet->proprietaire()->firstOrFail(), $cabinet, '000000141', 'dirigeant@entreprise-invitee.exemple.test', $motDePasse)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertFalse(Auth::check())
3. $this->assertFalse(app(TenantContext::class)->aUneSociete())
4. $this->assertNotNull($courriel, 'L\'invitation, envoyée après sa transaction, hors de tout contexte et sans compte connecté (comme le semis du modèle « Cabinet »), s\'écrit dans « E-mails qui seraient partis ».')
5. $this->assertSame($cabinet, (int) $courriel->societe_id, 'Elle s\'écrit dans la société du cabinet qui invite.')
6. $this->assertStringContainsString('vous invite sur', $courriel->objet)
~~~~~

## `test_les_limites_d_envoi_du_reel_decident_dans_chaque_copie`

- **Ligne** : 170
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertStringStartsWith('Trop d\'e-mails envoyés en une heure', (string) $limite($premiere, DebitDesEmails::PAR_HEURE_ET_PAR_PERSONNE), 'Le 61e e-mail de l\'heure est refusé dans la copie, comme au réel.')
3. $this->assertNull($limite($seconde, DebitDesEmails::PAR_HEURE_ET_PAR_PERSONNE - 1), 'Le même compte d\'une autre copie a ses propres limites.')
~~~~~
