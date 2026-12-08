# `tests/Feature/Demonstration/JournalDAuditDeLaDemonstrationTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (1)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 8 ; sorts : retirer 1

## `test_chaque_geste_s_inscrit_en_gestion_des_acces_sans_jamais_le_lien_son_empreinte_ni_la_reference`

- **Ligne** : 29
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLeSiteDeDemonstration()` ; `app(DemanderUneDemonstrationAction::class)` ; `->handle($proprietaire, null, null)` ; `app(TenantContext::class)` ; `app(OuvrirLaDemonstrationAction::class)` ; `->handle($proprietaire)` ; `app(RenouvelerLeLienDeLaDemonstrationAction::class)` ; `->handle($proprietaire, 'password', null)` ….
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([ActionAuditee::DemonstrationCreee->value, ActionAuditee::DemonstrationOuverteParLeBouton->value, ActionAuditee::LienDeDemonstrationRenouvele->value, ActionAuditee::DemonstrationRecommencee->value, ActionAuditee::DemonstrationTerminee->value,], $entrees->pluck('action')->all())
3. $this->assertSame([CategorieAudit::Acces->value], $entrees->pluck('categorie')->unique()->values()->all())
4. $this->assertSame('Démonstration ouverte depuis le compte', ActionAuditee::DemonstrationOuverteParLeBouton->getLabel())
5. $this->assertEquals(['repere' => $creee->demonstration->repere, 'cause' => '30 jours'], json_decode((string) $entrees->last()?->nouvelles_valeurs, true))
6. $this->assertStringNotContainsString($secret, $tout)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
