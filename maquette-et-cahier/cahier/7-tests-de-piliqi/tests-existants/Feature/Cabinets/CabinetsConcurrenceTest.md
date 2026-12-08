# `tests/Feature/Cabinets/CabinetsConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (15), 14 (2)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 17 ; **assertions** (développées dans les aides) : 215 ; sorts : adapter 9, garder 6, retirer 2

## `test_deux_acceptations_simultanees_pour_le_meme_siren_ne_creent_qu_une_societe`

- **Ligne** : 79
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($premier, $siren, 'a@b.test')` ; `$this->inviterUneEntreprise($second, $siren, 'c@d.test')` ; `app(AccepterLInvitationAction::class)` ; `->handle($jetonDuSecond, self::donneesDAcceptation())` ; `->handle($jetonDuPremier, self::donneesDAcceptation())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (18) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
7. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
8. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
9. $this->assertFalse($resultat->successful())
10. $this->assertStringContainsString(AccepterLInvitationAction::MESSAGE_SIREN_INSCRIT, $resultat->errorOutput())
11. $this->assertSame(1, Societe::query()->where('siren', $siren)->count())
12. $this->assertSame(1, User::query()->where('societe_id', $client->id)->count())
13. $this->assertSame(1, DB::table('identifiants')->where('societe_id', $client->id)->count())
14. $this->assertSame(0, User::query()->where('email', 'c@d.test')->count())
15. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('etat', EtatDuLien::Actif->value)->count())
16. $this->assertSame([EtatInvitation::Acceptee, EtatInvitation::Caduque], InvitationCabinet::query()->withoutGlobalScopes()->orderBy('id')->pluck('etat')->all())
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_meme_invitation_acceptee_deux_fois_en_meme_temps_ne_cree_qu_une_societe`

- **Ligne** : 105
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'a@b.test')` ; `app(AccepterLInvitationAction::class)` ; `->handle($jeton, self::donneesDAcceptation())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
6. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
7. $this->assertFalse($resultat->successful())
8. $this->assertStringContainsString(InvitationInvalideException::MESSAGE, $resultat->errorOutput())
9. $this->assertSame(1, Societe::query()->where('siren', $siren)->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fin_de_lien_pendant_un_export_du_journal_passe_tout_entiere_avant_ou_apres`

- **Ligne** : 123
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `clientConfie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(MettreFinAuLienAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId))` ; `app(TenantContext::class)` ; `app(ExporterJournalDesEvenementsAction::class)` ; `->handle($collaborateur, $jour, $jour)` ; `->handle(User::query()->findOrFail($autreCollaborateurId), $jour, $jour)` ; `->handle($this->proprietaireDe($autreMagasin), $autreLien)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (21) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUneSociete()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertTrue($this->attendre($concurrente)->successful())
6. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
7. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
8. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
9. $this->assertSame([(string) CodeEvenement::ExportDeDonnees->value, (string) CodeEvenement::ModificationDesDroits->value, (string) CodeEvenement::ModificationDesDroits->value], array_slice($evenements, -3))
10. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUnCabinet()
11. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
12. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUneSociete()
13. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
14. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
15. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
16. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
17. $this->assertFalse($resultat->successful())
18. $this->assertStringContainsString('AuthorizationException', $resultat->errorOutput())
19. $this->assertSame(0, $exports())
20. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
21. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fin_de_lien_pendant_la_validation_d_un_achat_par_le_cabinet_passe_avant_ou_apres`

- **Ligne** : 154
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `clientConfie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAchatAction::class)` ; `->handle($collaborateur, Fournisseur::factory()->create(), [['produit_id' => Produit::factory()->create(['taux_tva' => 20])->id, 'quantite' => 2, 'pr…` ; `app(MettreFinAuLienAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($lienId))` ; `app(ValiderFactureAchatAction::class)` ; `->handle($collaborateur, $factureAchat)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client »).
- **Ce que les assertions deviennent** : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUneSociete()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertTrue($this->attendre($concurrente)->successful())
6. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
7. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
8. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
9. $this->assertSame(EtatDuLien::Termine, $lien->fresh()->etat)
10. $this->assertSame('validee', DB::table('factures_achat')->where('id', $factureAchat->id)->value('statut'))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_invitations_simultanees_du_meme_siren_par_le_meme_cabinet_n_en_creent_qu_une`

- **Ligne** : 173
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE`.
- **Geste** : `app(TenantContext::class)` ; `app(InviterUneEntrepriseAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), Societe::query()->findOrFail($cabinetId), $siren, 'a@b.test', self::MOT_DE_PASSE)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, $siren, 'a@b.test', self::MOT_DE_PASSE)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertTrue($this->attendre($concurrente)->successful())
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
8. $this->assertSame(1, DB::table('invitations_cabinet')->where('siren', $siren)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_acceptations_simultanees_de_demandes_de_deux_cabinets_ne_laissent_qu_un_lien_actif`

- **Ligne** : 192
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $premier)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $second)` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle(User::query()->findOrFail($secondId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($demandeId))` ; `->handle($this->proprietaireDuCabinet($premier), $demandeDuPremier)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
7. $this->assertTrue($this->attendre($concurrente)->successful())
8. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
10. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
11. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->where('etat', EtatDuLien::Actif->value)->count())
12. $this->assertSame([EtatDuLien::Termine, EtatDuLien::Actif], [$demandeDuPremier->fresh()->etat, $demandeDuSecond->fresh()->etat])
13. $this->assertSame('remplace', $demandeDuPremier->fresh()->motif_fin->value)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_confier_un_client_pendant_la_fin_du_lien_ne_laisse_aucun_acces`

- **Ligne** : 215
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()`, `lierLeCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $client)` ; `app(ConfierDesClientsAction::class)` ; `->handle(User::query()->findOrFail($proprietaireDuCabinetId), User::query()->findOrFail($collaborateurId), [$lienId])` ; `app(MettreFinAuLienAction::class)` ; `->handle($client->proprietaire()->sole(), $lien)`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
6. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
7. $this->assertFalse($resultat->successful())
8. $this->assertStringContainsString(ConfierDesClientsAction::MESSAGE_CLIENT_NON_LIE, $resultat->errorOutput())
9. $this->assertSame(0, DB::table('clients_confies')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_suspendre_un_collaborateur_pendant_qu_il_valide_un_achat_chez_un_client`

- **Ligne** : 237
- **Sort** : retirer
- **Module** : 14
- **Clé** : —
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `clientConfie()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAchatAction::class)` ; `->handle($collaborateur, Fournisseur::factory()->create(), [['produit_id' => Produit::factory()->create(['taux_tva' => 20])->id, 'quantite' => 2, 'pr…` ; `->set(Magasin::query()->findOrFail($magasinId))` ; `app(ValiderFactureAchatAction::class)` ; `->handle(User::query()->findOrFail($collaborateurId), FactureAchat::query()->findOrFail($factureId))` ; `app(ChangerStatutCompteAction::class)`.
- **Raison du retrait** : le test vérifie qu'un compte d'un cabinet lié, ou l'expert-comptable déclaré, écrit ou lit dans un établissement de son client ce que la règle lui interdit : une fiche de fournisseur, un achat, une pièce, un inventaire, les fiches des fournisseurs, les chiffres clés ou les graphiques du client (`cabinets.md`, « Le cabinet hors des établissements de son client (décision du 07/12/2026) » : « Ils ne voient ni les fiches des clients, des fournisseurs, des produits ou des services… », « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse », « Ni le cabinet lié ni l'expert-comptable déclaré ne voient les chiffres clés ni les graphiques du tableau de bord de leur client »).
- **Ce que les assertions deviennent** : le même geste est refusé : la base refuse l'écriture au nom d'un compte d'un cabinet ou de l'expert-comptable déclaré, et le panneau de l'établissement du client rend `page.introuvable` ; le cabinet ne lit que les pièces des huit cases, dans le dossier du client (« Ventes et achats »), au module 14.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CabinetsConcurrenceTest::clientConfie() → TestCase::ouvrirUneSociete()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
8. $this->assertFalse($resultat->successful())
9. $this->assertSame('brouillon', DB::table('factures_achat')->where('id', $factureId)->value('statut'))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_invitation_d_un_siren_pris_et_une_designation_simultanees_ne_creent_qu_une_demande`

- **Ligne** : 259
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE`.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle(User::query()->findOrFail($proprietaireClientId), Societe::query()->findOrFail($clientId), Societe::query()->findOrFail($cabinetId))` ; `app(InviterUneEntrepriseAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, (string) $magasin->societe->siren, 'compta@cliente.test', self::MOT_DE_PASSE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
8. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->whereIn('etat', [EtatDuLien::DemandeParLeCabinet->value, EtatDuLien::Actif->value])->count())
9. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_acceptation_et_une_nouvelle_invitation_du_meme_cabinet_a_l_expiration_ne_s_interbloquent_pas`

- **Ligne** : 280
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 09:59:59'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE`.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'a@b.test')` ; `app(InviterUneEntrepriseAction::class)` ; `->handle(User::query()->findOrFail($proprietaireId), Societe::query()->findOrFail($cabinetId), $autreSiren, 'c@d.test', self::MOT_DE_PASSE)` ; `app(AccepterLInvitationAction::class)` ; `->handle($jeton, self::donneesDAcceptation())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertTrue($this->attendre($concurrente)->successful())
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
8. $this->assertSame(1, Societe::query()->where('siren', $siren)->count())
9. $this->assertSame(1, DB::table('invitations_cabinet')->where('siren', $autreSiren)->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_acceptations_simultanees_a_la_meme_adresse_pour_deux_siren_ne_creent_qu_une_societe`

- **Ligne** : 303
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $premier, 'meme@adresse.test')` ; `$this->inviterUneEntreprise($cabinet, $second, 'meme@adresse.test')` ; `app(AccepterLInvitationAction::class)` ; `->handle($jetonDuSecond, self::donneesDAcceptation())` ; `->handle($jetonDuPremier, self::donneesDAcceptation())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
6. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
7. $this->assertFalse($resultat->successful())
8. $this->assertStringContainsString(AccepterLInvitationAction::MESSAGE_ADRESSE_PRISE, $resultat->errorOutput())
9. $this->assertSame([1, 0], [Societe::query()->where('siren', $premier)->count(), Societe::query()->where('siren', $second)->count()])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retrait_de_l_ordre_pendant_une_acceptation_de_demande_ne_s_interbloque_pas_et_n_oublie_aucun_lien`

- **Ligne** : 329
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)` ; `app(RetirerLInscriptionALOrdreAction::class)` ; `->handle(Societe::query()->findOrFail($cabinetId), new InterventionDeLEditeur('Radiation publiée au tableau de l\'Ordre.', 'DOSSIER-2026-0101', ['ali…` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $demande)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertTrue($this->attendre($concurrente)->successful())
6. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
7. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
8. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
9. $this->assertSame(EtatDuLien::Termine, $demande->fresh()->etat)
10. $this->assertSame('cabinet_plus_verifie', $demande->fresh()->motif_fin->value)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_acceptation_de_lien_pendant_la_revocation_du_cabinet_ne_laisse_aucun_lien_actif`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)` ; `app(EnvoyerCodeDeConfirmationAction::class)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `app(RevoquerSocieteAction::class)` ; `->handle(Societe::query()->findOrFail($cabinetId), new InterventionDeLEditeur('Courrier de vérification détourné, titulaire reçu.', 'DOSSIER-2026-010…` ; `app(AccepterLaDemandeDeLienAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
5. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
6. $this->assertTrue($this->attendre($concurrente)->successful())
7. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
8. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
9. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
10. $this->assertSame([EtatDuLien::Termine, 'societe_revoquee'], [$demande->fresh()->etat, $demande->fresh()->motif_fin->value])
11. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('etat', EtatDuLien::Actif->value)->count())
12. $this->assertSame(StatutSociete::Revoquee, $cabinet->fresh()->statut)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_acceptation_et_un_refus_simultanes_de_la_meme_invitation_ne_laissent_qu_une_issue`

- **Ligne** : 378
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, $siren, 'a@b.test')` ; `app(RefuserLInvitationAction::class)` ; `->handle($jeton)` ; `app(AccepterLInvitationAction::class)` ; `->handle($jeton, self::donneesDAcceptation())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLaLigneEstVerrouillee() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
6. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
7. $this->assertFalse($resultat->successful())
8. $this->assertStringContainsString(InvitationInvalideException::MESSAGE, $resultat->errorOutput())
9. $this->assertSame([EtatInvitation::Acceptee, 1], [InvitationCabinet::query()->withoutGlobalScopes()->sole()->etat, Societe::query()->where('siren', $siren)->count()])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_acceptation_d_un_rattachement_et_le_retrait_de_la_demande_simultanes_ne_laissent_qu_une_issue`

- **Ligne** : 396
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $magasin->societe, 'compta@cliente.test')` ; `app(RetirerLaDemandeDeLienAction::class)` ; `->handle(User::query()->findOrFail($proprietaireDuCabinetId), LienCabinet::query()->withoutGlobalScopes()->findOrFail($demandeId))` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($this->proprietaireDe($magasin), $demande)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
8. $this->assertFalse($resultat->successful())
9. $this->assertStringContainsString(AccepterLaDemandeDeLienAction::MESSAGE_PLUS_VALABLE, $resultat->errorOutput())
10. $this->assertSame([EtatDuLien::Actif, null], [$demande->fresh()->etat, DB::table('liens_cabinet')->value('jeton_hache')])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_d_une_inscription_pendant_l_acceptation_d_un_rattachement_ne_s_interbloque_pas`

- **Ligne** : 418
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->demanderLeRattachement($cabinet, $societe, 'compta@cliente.test')` ; `app(CloreLInscriptionAction::class)` ; `app(AccepterLaDemandeDeLienAction::class)` ; `->handle($societe->proprietaire()->sole(), $demande)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::concurrencerDesQueLeRegistreEstVerrouille() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
4. $this->assertTrue($this->attendre($concurrente)->successful())
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
8. $this->assertTrue($societe->fresh()->estClose())
9. $this->assertSame([EtatDuLien::Termine, 'inscription_close'], [$demande->fresh()->etat, $demande->fresh()->motif_fin->value])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_d_une_inscription_avec_un_cabinet_pendant_une_transmission_de_la_propriete_ne_s_interbloque_pas`

- **Ligne** : 459
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUnCabinet()`, `inscrireUneSociete()`, `lierLeCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 09:00:00'))` ; `$this->travelTo(self::aParis('2026-11-04 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $societe)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($proprietaire, $societe->fresh(), $cabinet)` ; `app(TenantContext::class)` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $societe->fresh(), ['name' => 'Alice Martin'], null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), Au…` ; `$this->demanderLaTransmission($proprietaire->refresh(), $administrateur, self::MOT_DE_PASSE_CHOISI)` ; `app(CloreLInscriptionAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame(0, $societe->magasins()->count())
4. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreQueLeProcessusAttendeUnVerrou()
5. $this->assertInstanceOf(InvokedProcess::class, $concurrente) ⟵ CabinetsConcurrenceTest::attendre()
6. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ CabinetsConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
7. $this->fail($erreur->getMessage()) ⟵ CabinetsConcurrenceTest::attendre()
8. $this->assertTrue($resultat->successful(), $resultat->errorOutput())
9. $this->assertTrue(Societe::query()->findOrFail($societeId)->estClose())
10. $this->assertSame([RoleSociete::Proprietaire, null], [$administrateur->fresh()->role_societe, $administrateur->fresh()->email])
11. $this->assertSame($avecLeCabinet === 'lien' ? EtatDuLien::Termine : EtatDuLien::Retire, $lien->fresh()->etat)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
