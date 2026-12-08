# `tests/Feature/Demonstration/TrenteJoursTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 22 ; sorts : retirer 2

## `test_la_copie_vit_trente_jours_au_calendrier_de_paris_puis_se_termine_tout_juste`

- **Ligne** : 49
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo($creation)` ; `$this->travelTo($fin->subSecond())` ; `$this->travelTo($fin)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `$this->artisan('demonstration:marquer-les-fins')` ; `app(TenantContext::class)` ; `app(CarteDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant($fin, $premiere->demonstration->fin_le)
4. ->assertSuccessful()
5. $this->assertSame(EtatDeLaDemonstration::Prete, Demonstration::query()->withoutGlobalScopes()->findOrFail($premiere->demonstration->getKey())->etat)
6. ->assertSuccessful()
7. $this->assertSame([EtatDeLaDemonstration::Terminee, CauseDeLaFin::TrenteJours], [$terminee->etat, $terminee->cause_de_la_fin])
8. $this->assertSame([null, 'systeme'], [$entree->auteur_id, $entree->origine])
9. $this->assertSame('supprimer', collect($this->messagesRecus())->last()['quoi'] ?? null)
10. $this->assertSame(CarteDeLaDemonstration::A_CREER, $carte['etat'] ?? null)
11. $this->assertContains('Votre démonstration précédente s\'est terminée le '.$jourDeFin.'.', $carte['notes'] ?? [])
12. $this->assertNotSame($premiere->demonstration->getKey(), $seconde->demonstration->getKey())
13. $this->assertNotSame($premiere->lien, $seconde->lien)
14. $this->assertNotSame($premiere->demonstration->reference, $seconde->demonstration->reference)
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_validation_de_la_societe_ne_touche_pas_la_copie`

- **Ligne** : 79
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderUneDemonstrationAction::class)` ; `->handle($societe->proprietaire()->firstOrFail(), null, null)` ; `app(TenantContext::class)` ; `$this->saisirLeCodeDuCourrier($societe)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertSame([EtatDeLaDemonstration::Prete, $demonstration->empreinte_du_lien, 1], [$relue->etat, $relue->empreinte_du_lien, $relue->generation_du_lien])
3. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
4. $this->assertMemeInstant($demonstration->fin_le, $relue->fin_le)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
