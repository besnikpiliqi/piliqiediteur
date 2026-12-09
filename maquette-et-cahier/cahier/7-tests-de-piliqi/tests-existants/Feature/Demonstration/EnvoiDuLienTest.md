# `tests/Feature/Demonstration/EnvoiDuLienTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (3)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 15 ; sorts : retirer 3

## `test_l_e_mail_part_a_l_adresse_de_connexion_confirmee_sans_l_identifiant_avec_le_repere_et_la_phrase_du_secret`

- **Ligne** : 32
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Mail::assertSent(LienDeLaDemonstrationMail::class, function (LienDeLaDemonstrationMail $mail) use ($proprietaire, $resultat): bool { $html = html_entity_decode($mail->render(), ENT_QUOTES | ENT_HTML5); $identifiant = $proprietaire->identifiantDeConnexion(); return $mail->hasTo((string) $proprietaire->email) && count($mail->to) === 1 && $mail->envelope()->subject === LienDeLaDemonstrationMail::OBJET && str_contains($html, DemanderUneDemonstrationAction::adresseDuLien((string) $resultat->lien)) && str_contains($html, LienDeLaDemonstrationMail::PHRASE_DU_SECRET) && str_contains($html, $resultat->demonstration->repere) && $identifiant !== null && ! str_contains($html, $identifiant); })
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_cinq_renouvellements_par_jour_le_sixieme_est_refuse_en_clair`

- **Ligne** : 55
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($proprietaire, 'password', null)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(RenouvelerLeLienDeLaDemonstrationAction::class)->handle($proprietaire, 'password', null), LogicException::class, RenouvelerLeLienDeLaDemonstrationAction::MESSAGE_TROP_DE_RENOUVELLEMENTS)
3. Mail::assertSentCount(1 + RenouvelerLeLienDeLaDemonstrationAction::PAR_JOUR)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_le_transport_log_le_lien_est_masque_dans_le_journal`

- **Ligne** : 71
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString(MasquerLeLienDansLeJournal::REMPLACEMENT, $contenu)
3. $this->assertStringNotContainsString((string) $resultat->lien, $contenu)
4. $this->assertStringContainsString($resultat->demonstration->repere, $contenu)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
