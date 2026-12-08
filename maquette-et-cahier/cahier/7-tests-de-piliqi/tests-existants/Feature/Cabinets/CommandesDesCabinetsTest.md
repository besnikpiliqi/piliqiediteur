# `tests/Feature/Cabinets/CommandesDesCabinetsTest.php`

- **Sort du fichier** : garder
- **Module** : 13 (4)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 47 ; sorts : garder 4

## `test_l_expiration_ferme_les_invitations_et_demandes_perimees_societe_par_societe`

- **Ligne** : 31
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-15 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($premier, SocieteFactory::sirenFictif(), 'a@b.test')` ; `$this->inviterUneEntreprise($second, SocieteFactory::sirenFictif(), 'c@d.test')` ; `$this->inviterUneEntreprise($premier, SocieteFactory::sirenFictif(), 'e@f.test')` ; `$this->artisan('app:expirer-invitations-cabinets')` ; `DB::table('invitations_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. ->assertSuccessful()
6. $this->assertSame([EtatInvitation::Expiree, EtatInvitation::Expiree, EtatInvitation::Ouverte], $etats->pluck('etat')->all())
7. $this->assertSame([true, true, false], $etats->map(fn (InvitationCabinet $invitation): bool => $invitation->close_le !== null)->all())
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('invitations_cabinet')->where('email', 'e@f.test')->update(['etat' => 'expiree'])), QueryException::class, GardesDesCabinets::INVITATIONS)
9. $this->assertNotSame('', $recente)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_purge_efface_les_invitations_closes_depuis_quarante_huit_heures_quel_que_soit_leur_etat`

- **Ligne** : 51
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-02 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-03 10:00:01'))` ; `$this->travelTo(self::aParis('2026-10-08 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'acceptee@b.test')` ; `$this->accepterLInvitation($acceptee)` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'retiree@b.test')` ; `app(RetirerLInvitationAction::class)` ; `->handle($proprietaire, InvitationCabinet::query()->withoutGlobalScopes()->where('email', 'retiree@b.test')->sole())` ; `app(RefuserLInvitationAction::class)` ; `->handle($this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'refusee@b.test'))` ; `$this->inviterUneEntreprise($cabinet, SocieteFactory::sirenFictif(), 'refusee@b.test')` ….
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertSuccessful()
4. $this->assertSame(4, DB::table('invitations_cabinet')->count())
5. ->assertSuccessful()
6. $this->assertEqualsCanonicalizing(['refusee@b.test', 'ouverte@b.test'], DB::table('invitations_cabinet')->pluck('email')->all())
7. ->assertSuccessful()
8. $this->assertSame([], DB::table('invitations_cabinet')->where('email', 'refusee@b.test')->pluck('id')->all())
9. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('etat', EtatDuLien::Actif->value)->count())
10. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::InvitationAcceptee))
11. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::InvitationRefusee))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expiration_d_une_demande_de_rattachement_efface_son_jeton`

- **Ligne** : 79
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-12 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-19 10:00:01'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->demanderLeRattachement($cabinet, $client, 'compta@cliente.test')` ; `$this->artisan('app:expirer-invitations-cabinets')` ; `$this->get(route('cabinets.rattachement.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. ->assertSuccessful()
5. $this->assertSame([EtatDuLien::Expire, null], [LienCabinet::query()->withoutGlobalScopes()->sole()->etat, DB::table('liens_cabinet')->value('jeton_hache')])
6. ->assertStatus(410)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_horaire_rattache_chaque_siren_dont_le_cabinet_est_verifie_et_rien_d_autre`

- **Ligne** : 99
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($this->ouvrirUneSociete(['nom' => 'A', 'siren' => SocieteFactory::sirenFictif()]), siren: $sirenVerifie)` ; `$this->declarerSonExpertComptable($this->ouvrirUneSociete(['nom' => 'B', 'siren' => SocieteFactory::sirenFictif()]), siren: $sirenVerifie, email: 'b@…` ; `$this->declarerSonExpertComptable($this->ouvrirUneSociete(['nom' => 'C', 'siren' => SocieteFactory::sirenFictif()]), siren: $sirenSuspendu, email: 'c…` ; `$this->declarerSonExpertComptable($this->ouvrirUneSociete(['nom' => 'D', 'siren' => SocieteFactory::sirenFictif()]), siren: '000000927', email: 'd@au…` ; `DB::table('societes')` ; `$this->artisan('app:rattacher-experts-comptables')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
7. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
8. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
9. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
10. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
11. ->expectsOutput('1 SIREN de cabinet vérifié avec une déclaration en attente.')
12. ->assertSuccessful()
13. $this->assertSame([$sirenVerifie], Bus::dispatched(RattacherLesDeclarationsDuSiren::class)->slice($avant)->map(fn (RattacherLesDeclarationsDuSiren $tache): string => $tache->siren)->values()->all())
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
