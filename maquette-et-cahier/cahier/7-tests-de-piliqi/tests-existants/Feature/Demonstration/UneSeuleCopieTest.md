# `tests/Feature/Demonstration/UneSeuleCopieTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (7)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 55 ; sorts : retirer 7

## `test_une_seconde_demande_montre_la_copie_en_cours_sans_second_message`

- **Ligne** : 41
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($premiere->demonstration->getKey(), $seconde->demonstration->getKey())
3. $this->assertNull($seconde->lien)
4. $this->assertSame(['creer'], array_column($this->messagesRecus(), 'quoi'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_jeton_apres_une_reponse_perdue_rend_la_meme_copie_sans_le_lien`

- **Ligne** : 54
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, $jeton, null)` ; `app(TenantContext::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotNull($premiere->lien)
3. $this->assertSame($premiere->demonstration->getKey(), $repetee->demonstration->getKey())
4. $this->assertNull($repetee->lien)
5. $this->assertSame(1, Demonstration::query()->withoutGlobalScopes()->count())
6. Mail::assertSentCount(1)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_seconde_demonstration_en_cours_pour_la_meme_societe`

- **Ligne** : 70
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `DB::table('demonstrations')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->expectException(UniqueConstraintViolationException::class)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_trois_echecs_a_une_heure_d_ecart_la_copie_se_termine_et_une_nouvelle_demande_est_permise`

- **Ligne** : 81
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-16 '.$heure))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `$this->artisan('demonstration:relancer-les-messages')` ; `app(TenantContext::class)` ; `app(CarteDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([EtatDeLaDemonstration::Terminee, CauseDeLaFin::Echec, 3], [$relue->etat, $relue->cause_de_la_fin, $relue->essais_en_echec])
4. Mail::assertSent(AlerteEditeurMail::class)
5. $this->assertSame(CarteDeLaDemonstration::A_CREER, $carte['etat'] ?? null)
6. $this->assertContains('Votre démonstration n\'a pas pu être créée le 16/11/2026. Vous pouvez la redemander.', $carte['notes'] ?? [])
7. $this->assertNotSame($demonstration->getKey(), $nouvelle->demonstration->getKey())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_creer_refuse_previent_l_editeur_puis_se_renvoie_une_fois_par_heure_jusqu_au_troisieme_echec`

- **Ligne** : 107
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-16 '.$heure))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `$this->artisan('demonstration:relancer-les-messages')` ; `app(TenantContext::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Mail::assertSent(AlerteEditeurMail::class, 1)
3. $this->assertSame([EtatDeLaDemonstration::EnEchec, 1], [$relue->etat, $relue->essais_en_echec])
4. ->assertSuccessful()
5. $this->assertSame(['creer', 'etat', 'etat', 'etat', 'creer', 'etat', 'etat', 'supprimer'], array_column($this->messagesRecus(), 'quoi'), 'Le « creer » repart une fois, à l\'heure de l\'échec suivant, jamais toutes les cinq minutes ; la fin envoie « supprimer ».')
6. $this->assertSame([EtatDeLaDemonstration::Terminee, CauseDeLaFin::Echec, 3], [$relue->etat, $relue->cause_de_la_fin, $relue->essais_en_echec])
7. Mail::assertSent(AlerteEditeurMail::class, 2)
8. $this->assertNotSame($demonstration->getKey(), $nouvelle->demonstration->getKey())
9. $this->assertNotNull($nouvelle->lien)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_envoi_qui_trouve_celui_de_sa_demonstration_en_cours_s_arrete_sans_echec_et_la_tache_reprend_son_message`

- **Ligne** : 138
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-16 10:00:59'))` ; `$this->travelTo(self::aParis('2026-11-16 10:01:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)` ; `app(BoiteDEnvoi::class)` ; `$this->artisan('demonstration:relancer-les-messages')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($verrou->get())
3. $this->assertSame(0, DB::table('failed_jobs')->count(), 'Le travail qui trouve l\'envoi en cours s\'arrête sans échec.')
4. $this->assertSame(['creer'], array_column($this->messagesRecus(), 'quoi'))
5. $this->assertNull($enAttente->prochain_essai_le)
6. ->assertSuccessful()
7. $this->assertNull($enAttente->fresh()?->accuse_le, 'Pas avant une minute : son travail est peut-être encore en route.')
8. ->assertSuccessful()
9. $this->assertNotNull($enAttente->fresh()?->accuse_le)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_plus_trois_creations_par_heure_depuis_la_meme_adresse_ip_toutes_societes_confondues`

- **Ligne** : 168
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($this->proprietaireDe($this->ouvrirUneSociete(['nom' => 'Société '.$i])), null, '203.0.113.7')` ; `app(TenantContext::class)` ; `->handle($quatrieme, null, '203.0.113.7')` ; `->handle($quatrieme, null, '198.51.100.9')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(DemanderUneDemonstrationAction::class)->handle($quatrieme, null, '203.0.113.7'), LogicException::class, DemanderUneDemonstrationAction::MESSAGE_TROP_DE_CREATIONS)
4. $this->assertNotNull(app(DemanderUneDemonstrationAction::class)->handle($quatrieme, null, '198.51.100.9')->lien)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
