# `tests/Feature/Demonstration/UnSeulTypeTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 24 ; sorts : retirer 2

## `test_les_pages_de_chaque_copie_ne_parlent_que_de_son_type`

- **Ligne** : 30
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(OuvertureDUneCopie::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertNotEmpty($interdits)
3. $reponse->assertOk() ⟵ UnSeulTypeTest::pagesDeLaCopie() → DemonstrationTestCase::entrerParLeLien()
4. $this->assertNotNull($temoin) ⟵ UnSeulTypeTest::pagesDeLaCopie() → DemonstrationTestCase::entrerParLeLien()
5. ->assertOk() ⟵ UnSeulTypeTest::pagesDeLaCopie()
6. ->assertOk() ⟵ UnSeulTypeTest::pagesDeLaCopie()
7. $this->assertNotFalse($debut, 'Le bandeau est en haut de la page d\'accueil du compte.') ⟵ UnSeulTypeTest::pagesDeLaCopie()
8. ->assertOk() ⟵ UnSeulTypeTest::pagesDeLaCopie()
9. $this->assertStringNotContainsString($interdit, $texte, "La copie « {$type} » nomme « {$interdit} » sur {$page}.")
10. $this->assertStringNotContainsString('autre démonstration', $texte, "La copie « {$type} » parle d'une autre démonstration sur {$page}.")
~~~~~

## `test_le_lien_d_une_invitation_du_cabinet_ne_nomme_aucun_type_et_n_ouvre_aucune_societe`

- **Ligne** : 73
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(OuvertureDUneCopie::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($cabinet->proprietaire()->firstOrFail(), $cabinet, '000000141', 'dirigeant@entreprise-invitee.exemple.test', $motDePasse)` ; `app(TenantContext::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (14) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(1, preg_match('#/invitation-cabinet/([A-Za-z0-9]{64})#', $html, $lien), 'L\'e-mail capturé porte le lien de l\'invitation.')
3. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
5. $page->assertOk()
6. ->assertSee('L\'entreprise invitée recevrait ce lien', false)
7. ->assertDontSee('<form', false)
8. $page->assertDontSee($type->getLabel())
9. ->assertForbidden()
10. ->assertDontSee(TypeDActivite::Commerce->getLabel())
11. $this->assertGuest()
12. ->assertForbidden()
13. $this->assertSame($societesAvant, $societesApres, 'Aucune société ne se crée dans la copie du cabinet.')
14. $this->assertSame(EtatInvitation::Ouverte, $etat, 'L\'invitation reste ouverte.')
~~~~~
