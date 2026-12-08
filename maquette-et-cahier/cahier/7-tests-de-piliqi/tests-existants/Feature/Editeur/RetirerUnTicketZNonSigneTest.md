# `tests/Feature/Editeur/RetirerUnTicketZNonSigneTest.php`

- **Sort du fichier** : adapter
- **Module** : 19 (3)
- **Objet** : Procédures de l'éditeur.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 42 ; sorts : adapter 3

## `test_la_procedure_retire_le_ticket_z_non_signe_puis_produit_le_vrai_ticket_z_de_sa_journee`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `magasinArreteParUnFauxTicketZ()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`.
- **Geste** : `$this->retirerParLaCommande($magasin, $fauxNumero)` ; `app(TenantContext::class)` ; `DB::statement('SET CONSTRAINTS ALL IMMEDIATE')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RetirerUnTicketZNonSigneTest::magasinArreteParUnFauxTicketZ() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parLeSysteme($magasin, '2026-10-07'), TicketZNonSigneException::class) ⟵ RetirerUnTicketZNonSigneTest::magasinArreteParUnFauxTicketZ()
3. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ RetirerUnTicketZNonSigneTest::retirerParLaCommande() → TestCase::lancerUneProcedureDeLEditeur()
4. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ RetirerUnTicketZNonSigneTest::retirerParLaCommande() → TestCase::lancerUneProcedureDeLEditeur()
5. ->expectsOutputToContain("Ticket Z {$fauxNumero} retiré du magasin BOUT (1 document(s) détaché(s)) ; tickets Z produits : Z-BOUT-2026-000002, Z-BOUT-2026-000003.")
6. ->assertSuccessful()
7. $this->assertSame([['2026-10-05', 'Z-BOUT-2026-000001'], ['2026-10-06', 'Z-BOUT-2026-000002'], ['2026-10-07', 'Z-BOUT-2026-000003']], ClotureCaisse::query()->orderBy('date_cloture')->get()->map(fn (ClotureCaisse $cloture): array => [$cloture->date_cloture, $cloture->numero])->all())
8. $this->assertSame([$vraiDu6->id, 1], [$ticketDu6->fresh()?->cloture_caisse_id, $vraiDu6->nombre_ventes])
9. $this->assertSame([['parametre' => 'ticket_z_non_signe', 'magasin' => ['id' => $vraiDu6->magasin_id, 'nom' => 'Ma Boutique'], 'ancienne_valeur' => ['numero' => 'Z-BOUT-2026-000002', 'journee' => '2026-10-06', 'documents_detaches' => 1], 'nouvelle_valeur' => null]], EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Evenement->value)->where('type', (string) CodeEvenement::ParametreDeConformite->value)->get()->map(fn (EnregistrementFiscal $evenement): mixed => $evenement->contenuSigne()['donnees']['details'])->filter(fn (mixed $details): bool => is_array($details) && ($details['parametre'] ?? null) === 'ticket_z_non_signe')->values()->all(),)
10. $this->assertSame(['editeur', self::JUSTIFICATION, ['alice', 'bruno'], ['documents_detaches' => 1, 'journee' => '2026-10-06', 'numero' => 'Z-BOUT-2026-000002']], [$entree->origine, $entree->justification, $entree->operateur['operateurs'], $entree->anciennes_valeurs])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_un_ticket_z_que_rien_ne_signe_se_retire`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `magasinArreteParUnFauxTicketZ()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `app(TenantContext::class)` ; `app(RetirerUnTicketZNonSigneAction::class)` ; `->handle($magasin->fresh(), 'Z-BOUT-2026-000001', $this->editeur())` ; `->handle($magasin->fresh(), 'Z-BOUT-2026-000099', $this->editeur())` ; `->handle($magasin->fresh(), $fauxNumero, new InterventionDeLEditeur(self::JUSTIFICATION, self::PIECE, ['alice']))` ; `DB::table('clotures_caisse')` ; `DB::table('factures')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RetirerUnTicketZNonSigneTest::magasinArreteParUnFauxTicketZ() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parLeSysteme($magasin, '2026-10-07'), TicketZNonSigneException::class) ⟵ RetirerUnTicketZNonSigneTest::magasinArreteParUnFauxTicketZ()
3. $this->assertThrows(fn () => app(RetirerUnTicketZNonSigneAction::class)->handle($magasin->fresh(), 'Z-BOUT-2026-000001', $this->editeur()), LogicException::class, RetirerUnTicketZNonSigneAction::MESSAGE_SIGNE)
4. $this->assertThrows(fn () => app(RetirerUnTicketZNonSigneAction::class)->handle($magasin->fresh(), 'Z-BOUT-2026-000099', $this->editeur()), LogicException::class, RetirerUnTicketZNonSigneAction::MESSAGE_INTROUVABLE)
5. $this->assertThrows(fn () => app(RetirerUnTicketZNonSigneAction::class)->handle($magasin->fresh(), $fauxNumero, new InterventionDeLEditeur(self::JUSTIFICATION, self::PIECE, ['alice'])), LogicException::class, RetirerUnTicketZNonSigneAction::MESSAGE_DEUX_OPERATEURS)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clotures_caisse')->where('id', $signe->id)->delete()), QueryException::class, 'clotures_caisse : table en ajout seul, suppression refusée')
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('factures')->where('id', $ticketDu5->id)->update(['cloture_caisse_id' => null])), QueryException::class, 'factures.cloture_caisse_id : valeur figée, changement refusé')
8. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::TicketZNonSigneRetire))
9. $this->assertSame(1, DB::table('factures')->where('id', $ticketDu6->id)->update(['cloture_caisse_id' => null]))
10. $this->assertSame(1, DB::table('clotures_caisse')->where('numero', $fauxNumero)->delete())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_refuse_sans_confirmation_ni_deux_operateurs_distincts`

- **Ligne** : 115
- **Sort** : adapter
- **Module** : 19
- **Clé** : à reprendre par le module 19
- **Données de départ** : préparation : setUp ; aides : `magasinArreteParUnFauxTicketZ()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `JUSTIFICATION`, `PIECE`.
- **Geste** : `$this->lancerUneProcedureDeLEditeur('editeur:magasin:retirer-ticket-z', $magasin->societe, [...$parametres, '--confirmer' => $magasin->societe->siren…` ; `$this->lancerUneProcedureDeLEditeur('editeur:magasin:retirer-ticket-z', $magasin->societe, $parametres, [['alice', 'secret-d-alice'], ['alice', 'secr…` ; `$this->lancerUneProcedureDeLEditeur('editeur:magasin:retirer-ticket-z', $magasin->societe, [...$parametres, 'magasin' => 'AILLEURS'], [['alice', 'sec…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ RetirerUnTicketZNonSigneTest::magasinArreteParUnFauxTicketZ() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CloturerLesJourneesAction::class)->parLeSysteme($magasin, '2026-10-07'), TicketZNonSigneException::class) ⟵ RetirerUnTicketZNonSigneTest::magasinArreteParUnFauxTicketZ()
3. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
4. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
5. ->expectsOutputToContain('Confirmation absente ou différente : rien n\'est fait.')
6. ->assertFailed()
7. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
8. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
9. ->expectsOutputToContain('Cette procédure exige deux opérateurs distincts : rien n\'est fait.')
10. ->assertFailed()
11. $pendante->expectsQuestion("Nom de l'opérateur{$suffixe}", $nom) ⟵ TestCase::lancerUneProcedureDeLEditeur()
12. ->expectsQuestion("Secret de l'opérateur{$suffixe}", $secret) ⟵ TestCase::lancerUneProcedureDeLEditeur()
13. ->expectsOutputToContain('Ce magasin n\'existe pas dans cette société : donnez son code.')
14. ->assertFailed()
15. $this->assertSame(1, DB::table('clotures_caisse')->where('magasin_id', $magasin->id)->where('numero', $fauxNumero)->count())
16. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::TicketZNonSigneRetire))
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
