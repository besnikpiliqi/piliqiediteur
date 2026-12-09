# `tests/Feature/Demonstration/BilletEtPolitiqueDeContenuTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 24 ; sorts : retirer 2

## `test_la_page_du_billet_porte_sa_politique_et_son_formulaire_vers_le_site_de_demonstration`

- **Ligne** : 32
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-18 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->reglerLeSiteDeDemonstration()` ; `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $reponse->assertOk()
3. $this->assertStringContainsString("form-action 'self' ".self::ORIGINE_DE_LA_DEMONSTRATION.';', $politique)
4. $this->assertSame(str_replace("form-action 'self'", "form-action 'self' ".self::ORIGINE_DE_LA_DEMONSTRATION, AjouterLesEnTetesDeSecurite::POLITIQUE_DE_CONTENU), $politique)
5. $this->assertSame(OuvrirMaDemonstrationController::POLITIQUE_DU_REFERENT, $reponse->headers->get('Referrer-Policy'))
6. $this->assertSame('strict-origin', OuvrirMaDemonstrationController::POLITIQUE_DU_REFERENT, 'Sous no-referrer, le navigateur enverrait « Origin: null » et le site de démonstration refuserait le billet.')
7. $this->assertStringContainsString('no-store', (string) $reponse->headers->get('Cache-Control'))
8. $this->assertStringNotContainsString('name="referrer"', $html, 'Aucune balise ne remplace la politique de la réponse.')
9. $this->assertStringContainsString('action="'.self::ORIGINE_DE_LA_DEMONSTRATION.'/entrer-par-le-compte"', $html)
10. $this->assertStringContainsString('src="'.asset('js/demonstration/envoyer-le-billet.js').'"', $html)
11. $this->assertSame(0, preg_match('~<script(?![^>]*\bsrc=)[^>]*>~i', $html), 'Aucun script écrit dans la page.')
12. $this->assertSame([MessagesSignes::AUDIENCE_DE_L_ENTREE, MessagesSignes::BILLET_D_ENTREE, $demonstration->reference, '2026-11-18T09:00:00Z'], [$billet['aud'], $billet['quoi'], $billet['reference'], $billet['emis_le']])
13. $this->assertSame(['aud', 'destinataire', 'emis_le', 'kid', 'nonce', 'quoi', 'reference', 'v'], array_keys($billet))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_autre_page_n_elargit_form_action_et_un_refus_ne_montre_que_son_message`

- **Ligne** : 63
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->reglerLeSiteDeDemonstration()` ; `app(TenantContext::class)` ; `$this->get('/robots.txt')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $refus->assertStatus(422)
3. ->assertSee(OuvrirLaDemonstrationAction::MESSAGE_AUCUNE_DEMONSTRATION)
4. $this->assertStringContainsString("form-action 'self';", (string) $refus->headers->get('Content-Security-Policy'))
5. $this->assertStringContainsString("form-action 'self';", (string) $this->get('/robots.txt')->headers->get('Content-Security-Policy'))
6. $this->assertSame(['Http/Controllers/Demonstration/EntrerDansLaDemonstrationController.php', 'Http/Controllers/OuvrirMaDemonstrationController.php', 'Http/Middleware/AjouterLesEnTetesDeSecurite.php'], $fichiers)
7. $this->assertStringContainsString("form-action 'self';", EntrerDansLaDemonstrationController::POLITIQUE_DE_CONTENU, 'La page du lien du site de démonstration n\'élargit pas form-action.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
